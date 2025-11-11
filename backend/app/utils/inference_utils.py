# utils/inference_utils.py
import io
import json
import numpy as np
import torch
import os
from PIL import Image
from typing import Dict
from torchvision import transforms

# --- Load JSON mappings with absolute paths ---
# Get the directory of this file
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAPPING_PATH = os.path.join(BASE_DIR, "mapping", "mapping.json")
INDEX_MAP_PATH = os.path.join(BASE_DIR, "mapping", "index_mapping.json")

try:
    with open(MAPPING_PATH, "r", encoding="utf-8") as f:
        disease_mapping: Dict[str, list] = json.load(f)
    with open(INDEX_MAP_PATH, "r", encoding="utf-8") as f:
        disease_index_mapping: Dict[str, list] = json.load(f)
    print(f"✅ Loaded mapping files from {BASE_DIR}/mapping/")
except Exception as e:
    print(f"❌ Error loading mapping files from {MAPPING_PATH}: {e}")
    raise RuntimeError(f"❌ Error loading mapping files: {e}")

# --- Image Preprocessing ---
def preprocess_image_from_bytes(image_bytes: bytes, target_size: tuple = (256, 256)) -> np.ndarray:
    """
    Convert image bytes to a normalized tensor array (1,3,H,W) matching training transforms:
    Resize -> ToTensor -> (optional Normalize)
    """
    # Define same pipeline as training
    preprocess = transforms.Compose([
        transforms.Resize(target_size),
        transforms.ToTensor(),
        # If training used Normalize, uncomment and set mean/std:
        # transforms.Normalize(mean=[0.485,0.456,0.406], std=[0.229,0.224,0.225])
    ])
    # Load image
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    # Apply preprocess: returns torch.Tensor [C,H,W]
    tensor = preprocess(img)
    # Convert to numpy array and add batch dimension
    return tensor.unsqueeze(0).numpy().astype(np.float32)

# --- Output Handling ---
def handle_model_output(pred_tensor: np.ndarray, fruit_key: str) -> dict:
    """
    Process raw ONNX output to get plant type, predicted disease, and probabilities.

    Returns:
      {
        "plant_type": str,
        "predicted_disease": (label: str, confidence: float),
        "probabilities": { label: confidence }
      }
    """
    if pred_tensor is None or pred_tensor.size == 0:
        raise ValueError("Prediction tensor is empty")
    if fruit_key not in disease_index_mapping or fruit_key not in disease_mapping:
        raise KeyError(f"Fruit key '{fruit_key}' not in mappings")

    # Get indices and labels for this fruit
    idxs = disease_index_mapping[fruit_key]
    labels = disease_mapping[fruit_key]

    # Extract and softmax
    raw_scores = pred_tensor[0, idxs]
    scores = torch.softmax(torch.tensor(raw_scores), dim=0)

    # Top prediction
    top_prob, top_idx = torch.max(scores, dim=0)
    top_label = labels[top_idx.item()]
    top_pct = round(top_prob.item() * 100, 2)

    # All probabilities
    all_pcts = { labels[i]: round(scores[i].item() * 100, 2) for i in range(len(idxs)) }

    return {
        "plant_type": fruit_key.capitalize(),
        "predicted_disease": (top_label, top_pct),
        "probabilities": all_pcts
    }
