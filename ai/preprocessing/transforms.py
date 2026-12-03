from torchvision import transforms
from PIL import Image, ImageOps
import torch

# Standard ImageNet normalization statistics
IMAGENET_MEAN = [0.485, 0.456, 0.406]
IMAGENET_STD = [0.229, 0.224, 0.225]

def get_inference_transforms(input_size=(224, 224)):
    """Inference preprocessing pipeline."""
    return transforms.Compose([
        transforms.Resize(input_size),
        transforms.ToTensor(),
        transforms.Normalize(mean=IMAGENET_MEAN, std=IMAGENET_STD)
    ])

def get_aspect_preserving_transforms(size=256, crop_size=224):
    """Aspect-ratio preserving inference transform (Resize smaller edge, then CenterCrop)."""
    return transforms.Compose([
        transforms.Resize(size),
        transforms.CenterCrop(crop_size),
        transforms.ToTensor(),
        transforms.Normalize(mean=IMAGENET_MEAN, std=IMAGENET_STD)
    ])

def get_training_transforms(input_size=(224, 224)):
    """Training data preprocessing with standard data augmentation."""
    return transforms.Compose([
        transforms.Resize(input_size),
        transforms.RandomHorizontalFlip(p=0.5),
        transforms.RandomRotation(degrees=15),
        transforms.ColorJitter(brightness=0.1, contrast=0.1),
        transforms.ToTensor(),
        transforms.Normalize(mean=IMAGENET_MEAN, std=IMAGENET_STD)
    ])

def frame_foliar_region_if_white_bg(img, white_thresh=215, margin=15):
    """
    If image is framed with a prominent white paper/desk background (e.g. leaf on paper),
    crops to the leaf bounding box with a margin so foliar features fill the receptive field.
    Does not alter standard laboratory images or full-bleed photographs.
    """
    import numpy as np
    arr = np.array(img.convert('RGB'))
    non_white = (arr[..., 0] <= white_thresh) | (arr[..., 1] <= white_thresh) | (arr[..., 2] <= white_thresh)
    ratio = non_white.mean()
    if 0.05 < ratio < 0.85:
        coords = np.argwhere(non_white)
        y0, x0 = coords.min(axis=0)
        y1, x1 = coords.max(axis=0) + 1
        h, w = arr.shape[:2]
        x0 = max(0, x0 - margin)
        y0 = max(0, y0 - margin)
        x1 = min(w, x1 + margin)
        y1 = min(h, y1 + margin)
        return img.crop((x0, y0, x1, y1))
    return img

def load_and_convert_image(image_source, auto_frame=False):
    """
    Safely load an image from filepath or PIL Image object and convert to RGB.
    Applies EXIF transpose so smartphone orientation tags are respected.
    If image has an alpha channel (RGBA / LA / PA), composite transparency onto 
    an explicit neutral white background to prevent dark boundary artifacts.
    Also handles Grayscale ('L') and palette ('P') modes reliably.
    Optionally frames foliar region when photographed on white paper.
    """
    if isinstance(image_source, str):
        img = Image.open(image_source)
    else:
        img = image_source

    # Respect camera orientation tags from smartphone EXIF metadata
    img = ImageOps.exif_transpose(img)

    if img.mode in ('RGBA', 'LA') or (img.mode == 'P' and 'transparency' in img.info):
        # Create neutral white canvas
        rgba_img = img.convert('RGBA')
        neutral_bg = Image.new('RGB', rgba_img.size, (255, 255, 255))
        # Composite using alpha channel as mask
        neutral_bg.paste(rgba_img, mask=rgba_img.split()[3])
        img = neutral_bg
    elif img.mode != 'RGB':
        img = img.convert('RGB')

    if auto_frame:
        img = frame_foliar_region_if_white_bg(img)

    return img

def preprocess_image_file(image_path, input_size=(224, 224)):
    """Load image from disk, convert to RGB with neutral alpha compositing, apply inference transforms, return 4D tensor batch."""
    try:
        img = load_and_convert_image(image_path)
        transform = get_inference_transforms(input_size)
        tensor = transform(img)
        return tensor.unsqueeze(0)  # Shape: (1, 3, H, W)
    except Exception as e:
        raise ValueError(f"Failed to preprocess image '{image_path}': {str(e)}")

