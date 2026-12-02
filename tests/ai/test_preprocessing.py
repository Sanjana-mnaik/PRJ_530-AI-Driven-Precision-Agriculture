import pytest
import os
import torch
from PIL import Image
from ai.preprocessing.transforms import get_inference_transforms, preprocess_image_file

def test_inference_transform_output_shape(tmp_path):
    img_path = os.path.join(tmp_path, "sample.jpg")
    img = Image.new("RGB", (300, 400), color="green")
    img.save(img_path)

    tensor_batch = preprocess_image_file(img_path, input_size=(224, 224))
    assert isinstance(tensor_batch, torch.Tensor)
    assert tensor_batch.shape == (1, 3, 224, 224)

def test_normalization_values(tmp_path):
    img_path = os.path.join(tmp_path, "sample.jpg")
    img = Image.new("RGB", (224, 224), color=(100, 150, 200))
    img.save(img_path)

    tensor_batch = preprocess_image_file(img_path)
    # Check that tensor is normalized (not raw 0-255 ints)
    assert tensor_batch.dtype == torch.float32
    assert float(tensor_batch.max()) <= 3.0
    assert float(tensor_batch.min()) >= -3.0

def test_rgba_neutral_matte_compositing(tmp_path):
    """RGBA images with alpha channels must be composited onto a neutral white background."""
    from ai.preprocessing.transforms import load_and_convert_image
    
    # Create an RGBA image with transparent regions
    rgba_path = os.path.join(tmp_path, "transparent.png")
    img = Image.new("RGBA", (100, 100), (0, 0, 0, 0)) # fully transparent
    # Draw green square in the center
    for x in range(25, 75):
        for y in range(25, 75):
            img.putpixel((x, y), (34, 139, 34, 255))
    img.save(rgba_path)

    converted = load_and_convert_image(rgba_path)
    assert converted.mode == "RGB"
    assert converted.size == (100, 100)
    
    # Corner should be neutral white (255, 255, 255)
    corner_pixel = converted.getpixel((0, 0))
    assert corner_pixel == (255, 255, 255), f"Expected white (255,255,255), got {corner_pixel}"
    
    # Center pixel should be green (34, 139, 34)
    center_pixel = converted.getpixel((50, 50))
    assert center_pixel == (34, 139, 34), f"Expected green (34,139,34), got {center_pixel}"

    # Preprocessing tensor must match shape (1, 3, 224, 224)
    tensor = preprocess_image_file(rgba_path)
    assert tensor.shape == (1, 3, 224, 224)

def test_grayscale_and_palette_conversion(tmp_path):
    """Grayscale ('L') and palette ('P') images must convert to 3-channel RGB without errors."""
    from ai.preprocessing.transforms import load_and_convert_image
    
    # Grayscale
    gray_path = os.path.join(tmp_path, "gray.jpg")
    gray_img = Image.new("L", (80, 80), color=128)
    gray_img.save(gray_path)
    
    converted_gray = load_and_convert_image(gray_path)
    assert converted_gray.mode == "RGB"
    assert converted_gray.getpixel((10, 10)) == (128, 128, 128)
    
    tensor_gray = preprocess_image_file(gray_path)
    assert tensor_gray.shape == (1, 3, 224, 224)
    
    # Palette
    pal_path = os.path.join(tmp_path, "pal.png")
    pal_img = Image.new("P", (50, 50))
    pal_img.putpalette([255, 0, 0] + [0] * 765)
    pal_img.save(pal_path)
    
    converted_pal = load_and_convert_image(pal_path)
    assert converted_pal.mode == "RGB"
    tensor_pal = preprocess_image_file(pal_path)
    assert tensor_pal.shape == (1, 3, 224, 224)

def test_deterministic_preprocessing(tmp_path):
    """Inference preprocessing must be strictly deterministic across repeated runs."""
    img_path = os.path.join(tmp_path, "det.jpg")
    img = Image.new("RGB", (250, 180), color=(80, 160, 90))
    img.save(img_path)

    tensor1 = preprocess_image_file(img_path)
    tensor2 = preprocess_image_file(img_path)
    assert torch.equal(tensor1, tensor2), "Inference preprocessing must be 100% deterministic"

