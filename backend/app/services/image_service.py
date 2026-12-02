import os
import uuid
from werkzeug.utils import secure_filename
from PIL import Image
from backend.app.config.config import Config

MIN_DIMENSION = 64

def validate_image_file(file_storage):
    """
    Validate uploaded file:
    - Presence check
    - Filename & Extension check
    - File size check
    - Image format, integrity, and minimum dimension check via PIL
    """
    if not file_storage or file_storage.filename == "":
        return False, "No file selected for upload."

    filename = secure_filename(file_storage.filename)
    ext = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""

    if ext not in Config.ALLOWED_EXTENSIONS:
        return False, f"Unsupported file extension '.{ext}'. Allowed formats: {', '.join(Config.ALLOWED_EXTENSIONS)}"

    # Check file size (seek to end)
    file_storage.seek(0, os.SEEK_END)
    file_length = file_storage.tell()
    file_storage.seek(0)

    if file_length > Config.MAX_CONTENT_LENGTH:
        return False, f"File size ({file_length / (1024*1024):.2f} MB) exceeds limit of {Config.MAX_CONTENT_LENGTH / (1024*1024):.0f} MB."

    if file_length == 0:
        return False, "Uploaded file is empty (0 bytes)."

    # Verify image integrity and dimensions using PIL
    try:
        img = Image.open(file_storage.stream)
        img.verify()
        file_storage.stream.seek(0)

        # Check resolution
        with Image.open(file_storage.stream) as img_check:
            w, h = img_check.size
            if w < MIN_DIMENSION or h < MIN_DIMENSION:
                file_storage.stream.seek(0)
                return False, f"Image dimensions too small ({w}x{h}px). Minimum {MIN_DIMENSION}x{MIN_DIMENSION}px required for reliable diagnostic analysis."
        file_storage.stream.seek(0)
    except Exception as e:
        file_storage.stream.seek(0)
        return False, f"Corrupted or invalid image file: {str(e)}"

    return True, "Valid image"

def save_uploaded_image(file_storage):
    """
    Save validated upload file with unique non-colliding filename.
    Returns (saved_filename, full_saved_path).
    """
    os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)

    original_filename = secure_filename(file_storage.filename)
    unique_filename = f"{uuid.uuid4().hex}_{original_filename}"
    save_path = os.path.join(Config.UPLOAD_FOLDER, unique_filename)

    file_storage.save(save_path)
    return unique_filename, save_path
