"""
KrishiAI — Image Validation & Pre-Inference Quality Assessment Service
Performs robust verification of image decodability, format, minimum resolution,
Laplacian blur variance, and foliar vegetation presence prior to neural network inference.
"""

import os
import io
import numpy as np
import torch
import torch.nn.functional as F
from PIL import Image, ImageOps
from torchvision.transforms.functional import to_tensor

# Discrete 3x3 Laplacian kernel for focus/blur measurement
_LAPLACIAN_KERNEL = torch.tensor(
    [[0.0, 1.0, 0.0],
     [1.0, -4.0, 1.0],
     [0.0, 1.0, 0.0]],
    dtype=torch.float32
).view(1, 1, 3, 3)

# Calibrated empirical thresholds
MIN_IMAGE_DIMENSION = 64
MAX_FILE_SIZE_BYTES = 16 * 1024 * 1024  # 16 MB
SUPPORTED_FORMATS = {"JPEG", "JPG", "PNG", "WEBP"}

# Blur variance threshold (normalized 0.0-1.0 tensor scale)
# Sharp leaves typically score 0.002 - 0.015; severely blurred images score < 0.00015
BLUR_VARIANCE_THRESHOLD = 0.00015

# Minimum plant foliar color ratio (HSV plant pigment mask)
# Real leaves typically show > 0.45; non-leaf scenes (vehicles, plain backgrounds) typically < 0.15
MIN_FOLIAR_COVERAGE_RATIO = 0.15


def validate_image_file_format_and_integrity(file_input):
    """
    Validates file decodability, extension, format, and minimum dimensions.
    Args:
        file_input: FileStorage, file-like object, or file path.
    Returns:
        (is_valid: bool, error_msg: str, metadata: dict)
    """
    try:
        # Determine stream or file path
        if isinstance(file_input, str):
            if not os.path.exists(file_input):
                return False, f"File does not exist: {file_input}", {}
            file_size = os.path.getsize(file_input)
            img = Image.open(file_input)
        elif hasattr(file_input, "read"):
            # FileStorage or BytesIO
            file_input.seek(0, os.SEEK_END)
            file_size = file_input.tell()
            file_input.seek(0)
            
            if file_size == 0:
                return False, "Uploaded image file is empty (0 bytes).", {}
            if file_size > MAX_FILE_SIZE_BYTES:
                return False, f"File exceeds maximum permissible size ({MAX_FILE_SIZE_BYTES // (1024 * 1024)}MB).", {}
                
            img = Image.open(file_input)
        else:
            return False, "Unsupported file input type.", {}

        # Verify PIL decodability
        fmt = (img.format or "").upper()
        if fmt == "JPG":
            fmt = "JPEG"
            
        if fmt not in SUPPORTED_FORMATS:
            return False, f"Unsupported image format '{fmt}'. Please upload JPEG, PNG, or WEBP.", {}

        width, height = img.size
        if width < MIN_IMAGE_DIMENSION or height < MIN_IMAGE_DIMENSION:
            return False, (
                f"Image resolution too low ({width}x{height}px). "
                f"Minimum {MIN_IMAGE_DIMENSION}x{MIN_IMAGE_DIMENSION}px required for reliable diagnosis."
            ), {}

        # Reset stream if applicable
        if hasattr(file_input, "seek"):
            file_input.seek(0)

        metadata = {
            "format": fmt,
            "width": width,
            "height": height,
            "file_size": file_size,
            "mode": img.mode
        }
        return True, "Valid image", metadata

    except Exception as e:
        if hasattr(file_input, "seek"):
            file_input.seek(0)
        return False, f"Corrupted or invalid image file: {str(e)}", {}


def calculate_blur_variance(pil_image):
    """
    Computes Laplacian variance on grayscale tensor.
    Low variance indicates severe motion blur, defocus, or lack of high-frequency edges.
    """
    gray = pil_image.convert("L")
    tensor = to_tensor(gray).unsqueeze(0)  # Shape: (1, 1, H, W)
    with torch.no_grad():
        lap = F.conv2d(tensor, _LAPLACIAN_KERNEL)
        var = lap.var().item()
    return float(var)


def calculate_foliar_ratio(pil_image):
    """
    Calculates proportion of pixels matching foliar plant pigmentation in HSV color space.
    Hues: Green, yellow, olive, brown, chlorotic vegetation (Hue 15 to 135 in 0-255 scale).
    """
    hsv = pil_image.convert("HSV")
    arr = np.array(hsv)
    h = arr[:, :, 0]
    s = arr[:, :, 1]
    v = arr[:, :, 2]
    # Hue: 15..135 (yellow-green-brown foliar), Saturation > 30, Value > 25
    foliar_mask = ((h >= 15) & (h <= 135)) & (s > 30) & (v > 25)
    ratio = float(np.mean(foliar_mask))
    return ratio


def calculate_foliar_lesion_metrics(pil_image):
    """
    Computes chlorophyll-green and necrotic-lesion ratios across the leaf area.
    Evaluates pigments strictly on confirmed plant foliar tissue (excluding background desks/paper).
    Distinguishes physically healthy green canopy from necrotic blight lesions.
    """
    rgb = np.array(pil_image.convert("RGB"))
    hsv = np.array(pil_image.convert("HSV"))
    h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
    
    # Plant foliar tissue mask in HSV: Hue 15 to 135 (yellow-green-brown plant pigments), Sat > 25, Val > 25
    foliar_mask = ((h >= 15) & (h <= 135)) & (s > 25) & (v > 25)
    total_foliar = int(np.sum(foliar_mask))
    
    if total_foliar < 100:
        # Fallback to non-white pixels if foliar mask is very sparse
        non_white = (rgb[..., 0] < 215) | (rgb[..., 1] < 215) | (rgb[..., 2] < 215)
        total_leaf = int(np.sum(non_white))
        if total_leaf < 100:
            return {"chlorophyll_ratio": 0.0, "necrotic_ratio": 0.0, "total_leaf_pixels": total_leaf}
        green_mask = non_white & (h >= 32) & (h <= 95) & (s > 25) & (v > 25)
        necrotic_mask = non_white & (((h >= 8) & (h <= 30) & (s > 35) & (v > 25)) | (v < 35))
        return {
            "chlorophyll_ratio": round(float(np.sum(green_mask) / total_leaf), 4),
            "necrotic_ratio": round(float(np.sum(necrotic_mask) / total_leaf), 4),
            "total_leaf_pixels": total_leaf
        }
        
    # Chlorophyll green across verified foliar canopy: Hue 32 to 95
    green_mask = foliar_mask & (h >= 32) & (h <= 95)
    green_ratio = float(np.sum(green_mask) / total_foliar)
    
    # Necrotic / chlorotic / dark lesion tissue across verified foliar canopy: Hue < 32 or dark necrosis V < 35
    necrotic_mask = foliar_mask & (((h < 32) & (s > 35)) | (v < 35))
    necrotic_ratio = float(np.sum(necrotic_mask) / total_foliar)
    
    return {
        "chlorophyll_ratio": round(green_ratio, 4),
        "necrotic_ratio": round(necrotic_ratio, 4),
        "total_leaf_pixels": total_foliar
    }


def assess_image_suitability(image_input):
    """
    Assesses whether an image is suitable for crop leaf pathology diagnosis.
    Returns:
        (is_suitable: bool, advisory_warning: str or None, diagnostics: dict)
    """
    try:
        if isinstance(image_input, str):
            img = Image.open(image_input)
        elif hasattr(image_input, "read"):
            image_input.seek(0)
            img = Image.open(image_input)
            image_input.seek(0)
        elif isinstance(image_input, Image.Image):
            img = image_input
        else:
            return False, "Invalid image object.", {}

        img = ImageOps.exif_transpose(img)
        rgb_img = img.convert("RGB")
        blur_var = calculate_blur_variance(rgb_img)
        foliar_ratio = calculate_foliar_ratio(rgb_img)
        lesion_metrics = calculate_foliar_lesion_metrics(rgb_img)

        is_blurry = blur_var < BLUR_VARIANCE_THRESHOLD
        is_non_foliar = foliar_ratio < MIN_FOLIAR_COVERAGE_RATIO

        diagnostics = {
            "blur_variance": round(blur_var, 6),
            "blur_threshold": BLUR_VARIANCE_THRESHOLD,
            "is_blurry": is_blurry,
            "foliar_ratio": round(foliar_ratio, 3),
            "foliar_threshold": MIN_FOLIAR_COVERAGE_RATIO,
            "is_non_foliar": is_non_foliar,
            "chlorophyll_ratio": lesion_metrics["chlorophyll_ratio"],
            "necrotic_ratio": lesion_metrics["necrotic_ratio"]
        }

        warnings = []
        if is_blurry:
            warnings.append(
                f"Image appears severely blurred or out of focus (variance {blur_var:.6f} < {BLUR_VARIANCE_THRESHOLD}). "
                "Fine foliar pustules or lesions may not be distinguishable. Please provide a clear, focused photograph."
            )
        if is_non_foliar:
            warnings.append(
                f"Low plant foliar coverage detected ({foliar_ratio*100.0:.1f}% < {MIN_FOLIAR_COVERAGE_RATIO*100.0:.0f}%). "
                "The image may not show a clear crop leaf. Please frame the diseased leaf prominently."
            )

        warning_msg = " ".join(warnings) if warnings else None
        is_suitable = not (is_blurry or is_non_foliar)

        return is_suitable, warning_msg, diagnostics

    except Exception as e:
        return False, f"Failed to assess image suitability: {str(e)}", {}
