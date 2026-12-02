import pytest
import io
from PIL import Image, ImageFilter
from werkzeug.datastructures import FileStorage
from backend.app.services.image_service import validate_image_file
from ai.inference.image_validator import (
    validate_image_file_format_and_integrity,
    assess_image_suitability,
    calculate_blur_variance,
    calculate_foliar_ratio
)

def create_mock_image_storage(filename="test.jpg", format="JPEG", size=(100, 100), color="green"):
    buf = io.BytesIO()
    img = Image.new("RGB", size, color=color)
    img.save(buf, format=format)
    buf.seek(0)
    return FileStorage(stream=buf, filename=filename, content_type=f"image/{format.lower()}")

def test_valid_jpg_image():
    file_storage = create_mock_image_storage("crop.jpg", "JPEG")
    is_valid, msg = validate_image_file(file_storage)
    assert is_valid is True
    assert msg == "Valid image"

def test_valid_png_image():
    file_storage = create_mock_image_storage("leaf.png", "PNG")
    is_valid, msg = validate_image_file(file_storage)
    assert is_valid is True

def test_invalid_extension():
    buf = io.BytesIO(b"fake pdf content")
    file_storage = FileStorage(stream=buf, filename="document.pdf", content_type="application/pdf")
    is_valid, msg = validate_image_file(file_storage)
    assert is_valid is False
    assert "Unsupported file extension" in msg

def test_corrupted_image_file():
    buf = io.BytesIO(b"NOT_AN_IMAGE_HEADER_DATA")
    file_storage = FileStorage(stream=buf, filename="fake.jpg", content_type="image/jpeg")
    is_valid, msg = validate_image_file(file_storage)
    assert is_valid is False
    assert "Corrupted or invalid image" in msg

def test_undersized_image_rejected():
    """Images with resolution under 64x64 must be rejected."""
    file_storage = create_mock_image_storage("tiny.jpg", "JPEG", size=(32, 32))
    is_valid, msg = validate_image_file(file_storage)
    assert is_valid is False
    assert "dimensions too small" in msg.lower()

def test_blurry_image_assessment():
    """Severely blurred images must be flagged with a blur warning."""
    # Create sharp green leaf mock with high frequency detail
    sharp_img = Image.new("RGB", (224, 224), color=(34, 139, 34))
    # Apply severe blur
    blurry_img = sharp_img.filter(ImageFilter.GaussianBlur(radius=15))
    
    is_suitable, warning, diag = assess_image_suitability(blurry_img)
    assert diag["is_blurry"] is True
    assert "blurred" in warning.lower()

def test_non_foliar_vegetation_assessment():
    """Non-foliar images (e.g. solid blue/gray with zero plant pigments) must be flagged."""
    blue_img = Image.new("RGB", (224, 224), color=(0, 0, 220))
    is_suitable, warning, diag = assess_image_suitability(blue_img)
    assert diag["is_non_foliar"] is True
    assert diag["foliar_ratio"] < 0.15
    assert "foliar" in warning.lower()
