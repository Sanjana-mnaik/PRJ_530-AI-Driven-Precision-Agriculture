import pytest
import os
import glob
from PIL import Image
from ai.training.train import train_and_save_model
from ai.inference.predictor import KrishiPredictor
from backend.app.config.config import Config

@pytest.fixture(scope="session")
def trained_model_setup():
    """Ensure trained PyTorch model weights exist before testing predictor."""
    if not os.path.exists(Config.MODEL_PATH) or not os.path.exists(Config.CLASS_MAP_PATH):
        train_and_save_model(epochs=1, batch_size=8)

def test_predictor_inference_synthetic(trained_model_setup, tmp_path):
    img_path = os.path.join(tmp_path, "test_leaf.jpg")
    img = Image.new("RGB", (224, 224), color=(34, 139, 34))
    img.save(img_path)

    predictor = KrishiPredictor()
    result = predictor.predict(img_path)

    assert "predicted_class" in result
    assert "confidence" in result
    assert 0.0 <= result["confidence"] <= 100.0
    assert "top_predictions" in result
    assert len(result["top_predictions"]) == 3
    assert "entropy" in result
    assert "normalized_entropy" in result
    assert 0.0 <= result["normalized_entropy"] <= 1.0
    assert result["is_calibrated"] is True
    assert result["model_version"] is not None

def test_predictor_inference_real_leaf(trained_model_setup):
    """Test inference on verified real leaf photograph from the test split."""
    test_dir = os.path.join(Config.PROJECT_ROOT, "ai", "dataset", "data", "test", "Tomato___healthy")
    real_images = glob.glob(os.path.join(test_dir, "*.jpg"))
    assert len(real_images) > 0, "Real test photographs should be present"

    real_img_path = real_images[0]
    predictor = KrishiPredictor()
    result = predictor.predict(real_img_path, crop_type="Tomato")

    assert result["predicted_class"] == "Tomato___healthy"
    assert result["detected_crop"] == "Tomato"
    assert result["is_healthy"] is True
    assert result["crop_conflict"] is False
    assert result["confidence"] > 80.0

def test_crop_conflict_detection(trained_model_setup):
    """
    When farmer selects 'Corn' for a Tomato leaf image,
    the system must detect crop conflict and issue an advisory warning rather than silently forcing a false prediction.
    """
    test_dir = os.path.join(Config.PROJECT_ROOT, "ai", "dataset", "data", "test", "Tomato___healthy")
    real_images = glob.glob(os.path.join(test_dir, "*.jpg"))
    assert len(real_images) > 0

    real_tomato_path = real_images[0]
    predictor = KrishiPredictor()
    result = predictor.predict(real_tomato_path, crop_type="Corn")

    # Primary prediction must remain the true visual detection
    assert result["predicted_class"] == "Tomato___healthy"
    assert result["detected_crop"] == "Tomato"
    # Crop conflict must be flagged
    assert result["crop_conflict"] is True
    assert result["conflict_warning"] is not None
    assert "Corn" in result["conflict_warning"]
    assert "Tomato" in result["conflict_warning"]
    # Best candidate within the selected crop is provided as reference
    assert result["selected_crop_candidate"] is not None
    assert result["selected_crop_candidate"]["crop"] == "Corn"

def test_top_three_candidate_predictions(trained_model_setup):
    """Verifies that top-3 candidate classes with crop names and calibrated confidences are returned."""
    test_dir = os.path.join(Config.PROJECT_ROOT, "ai", "dataset", "data", "test", "Potato___Early_blight")
    real_images = glob.glob(os.path.join(test_dir, "*.jpg"))
    assert len(real_images) > 0

    predictor = KrishiPredictor()
    result = predictor.predict(real_images[0])

    top3 = result["top_predictions"]
    assert len(top3) == 3
    assert top3[0]["confidence"] >= top3[1]["confidence"] >= top3[2]["confidence"]
    for item in top3:
        assert "class" in item
        assert "confidence" in item
        assert "crop" in item

def test_predictor_grape_and_pepper_inference(trained_model_setup):
    """Test inference on real Grape and Pepper test photographs."""
    grape_dir = os.path.join(Config.PROJECT_ROOT, "ai", "dataset", "data", "test", "Grape___Black_rot")
    grape_imgs = glob.glob(os.path.join(grape_dir, "*.jpg"))
    assert len(grape_imgs) > 0, "Real Grape test photographs should be present"

    predictor = KrishiPredictor()
    grape_res = predictor.predict(grape_imgs[0], crop_type="Grape")
    assert grape_res["detected_crop"] == "Grape"
    assert "Grape" in grape_res["predicted_class"]
    assert grape_res["crop_conflict"] is False

    pepper_dir = os.path.join(Config.PROJECT_ROOT, "ai", "dataset", "data", "test", "Pepper___Bacterial_spot")
    pepper_imgs = glob.glob(os.path.join(pepper_dir, "*.jpg"))
    assert len(pepper_imgs) > 0, "Real Pepper test photographs should be present"

    pepper_res = predictor.predict(pepper_imgs[0], crop_type="Chili / Pepper")
    assert pepper_res["detected_crop"] == "Chili / Pepper"
    assert "Pepper" in pepper_res["predicted_class"]
    assert pepper_res["crop_conflict"] is False

