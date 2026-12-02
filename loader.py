import os
import json
from PIL import Image
import torch
from torch.utils.data import Dataset, DataLoader
from ai.preprocessing.transforms import get_training_transforms, get_inference_transforms

TARGET_CLASSES = [
    "Corn___Common_rust",
    "Corn___healthy",
    "Grape___Black_rot",
    "Grape___Esca",
    "Grape___Leaf_blight",
    "Grape___healthy",
    "Pepper___Bacterial_spot",
    "Pepper___healthy",
    "Potato___Early_blight",
    "Potato___Late_blight",
    "Potato___healthy",
    "Tomato___Early_blight",
    "Tomato___Late_blight",
    "Tomato___healthy"
]

class RealPlantDataset(Dataset):
    """
    Verified Real-World Plant Leaf Disease Dataset Loader.
    Strictly loads genuine real photographs from PlantVillage (Hughes & Salathé 2015).
    Zero synthetic, procedural, or AI-generated images allowed.
    """
    def __init__(self, root_dir, split="train", transform=None, classes=None):
        self.root_dir = root_dir
        self.split = split
        self.transform = transform
        self.classes = sorted(classes) if classes is not None else TARGET_CLASSES
        self.class_to_idx = {cls_name: i for i, cls_name in enumerate(self.classes)}
        self.samples = []
        
        split_dir = os.path.join(self.root_dir, self.split)
        if not os.path.exists(split_dir):
            raise FileNotFoundError(
                f"Verified real-image split directory '{split_dir}' not found. "
                f"Please run 'python ai/dataset/download_real_dataset.py' first."
            )
            
        for cls_name in self.classes:
            cls_dir = os.path.join(split_dir, cls_name)
            if not os.path.exists(cls_dir):
                raise FileNotFoundError(f"Class folder '{cls_dir}' missing in real-image dataset split '{split}'.")
                
            image_files = sorted([
                os.path.join(cls_dir, f) for f in os.listdir(cls_dir)
                if f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp'))
            ])
            
            if len(image_files) == 0:
                raise ValueError(f"No real photographs found in '{cls_dir}'. Synthetic data is strictly prohibited.")
                
            cls_idx = self.class_to_idx[cls_name]
            for img_path in image_files:
                self.samples.append((img_path, cls_idx))

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx):
        path, label = self.samples[idx]
        try:
            img = Image.open(path).convert('RGB')
        except Exception as e:
            raise IOError(f"Failed to read genuine plant photograph at {path}: {str(e)}")
            
        if self.transform:
            img = self.transform(img)
        return img, label

def get_dataloaders(dataset_dir="ai/dataset/data", batch_size=16):
    """
    Constructs DataLoader instances for verified real training and validation sets.
    """
    train_ds = RealPlantDataset(dataset_dir, split="train", transform=get_training_transforms())
    val_ds = RealPlantDataset(dataset_dir, split="val", transform=get_inference_transforms())
    
    train_loader = DataLoader(train_ds, batch_size=batch_size, shuffle=True)
    val_loader = DataLoader(val_ds, batch_size=batch_size, shuffle=False)
    
    return train_loader, val_loader, train_ds.classes, train_ds.class_to_idx

def get_test_dataloader(dataset_dir="ai/dataset/data", batch_size=16):
    """
    Constructs DataLoader for the held-out real test set (never seen during training or validation).
    """
    test_ds = RealPlantDataset(dataset_dir, split="test", transform=get_inference_transforms())
    test_loader = DataLoader(test_ds, batch_size=batch_size, shuffle=False)
    return test_loader, test_ds.classes, test_ds.class_to_idx
