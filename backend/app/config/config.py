import os

class Config:
    """Base application configuration."""
    PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
    SECRET_KEY = os.environ.get("SECRET_KEY", "krishiai-dev-secret-key-review2")
    
    # Upload parameters
    UPLOAD_FOLDER = os.path.join(PROJECT_ROOT, "uploads")
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB max limit
    ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "webp"}
    
    # Database parameters
    DATABASE_PATH = os.environ.get("DATABASE_PATH", os.path.join(PROJECT_ROOT, "database", "krishiai.db"))
    
    # AI Model parameters
    MODEL_PATH = os.environ.get("MODEL_PATH", os.path.join(PROJECT_ROOT, "ai", "models", "weights", "krishi_model.pth"))
    CLASS_MAP_PATH = os.environ.get("CLASS_MAP_PATH", os.path.join(PROJECT_ROOT, "ai", "models", "weights", "class_mapping.json"))
    
    # Model Specs
    INPUT_SIZE = (224, 224)
    MODEL_VERSION = "KrishiAI-MobileNetV2-v1.0"
