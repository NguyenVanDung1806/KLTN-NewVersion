"""
Diagnosis API Router
Handles plant disease diagnosis from image uploads
"""
import os
import numpy as np
import onnxruntime as ort
from fastapi import APIRouter, File, UploadFile, HTTPException, Form
from fastapi.responses import JSONResponse
from PIL import Image
import io

# Import utilities
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.inference_utils import preprocess_image_from_bytes, handle_model_output

router = APIRouter()

# Global model variables
session = None
input_name = None
output_name = None

# Treatment database
TREATMENT_DATABASE = {
    "Tomato___Late_blight": {
        "severity": "Cao",
        "symptoms": "Đốm nâu đen trên lá, thân, trái bị thối nhanh",
        "causes": "Nấm Phytophthora infestans, môi trường ẩm ướt",
        "treatment": [
            "Loại bỏ ngay lá và cành bị bệnh, tiêu hủy xa vườn",
            "Phun thuốc fungicide: Mancozeb 80WP (2-3g/lít) hoặc Ridomil Gold 68WG (1.5-2g/lít)",
            "Phun 2-3 lần cách nhau 7-10 ngày, tốt nhất vào sáng sớm hoặc chiều mát",
            "Cải thiện thoát nước, tăng thông gió giữa các cây"
        ],
        "prevention": [
            "Chọn giống kháng bệnh",
            "Tránh tưới nước vào buổi tối",
            "Tăng khoảng cách giữa cây (40-50cm)",
            "Luân canh với cây họ đậu"
        ],
        "cost": "100,000 - 200,000 VNĐ/sào",
        "timeline": "Cải thiện sau 5-7 ngày, hoàn toàn sau 2-3 tuần"
    },
    "Tomato___Early_blight": {
        "severity": "Trung bình",
        "symptoms": "Đốm tròn màu nâu có vòng tròn đồng tâm trên lá già",
        "causes": "Nấm Alternaria solani",
        "treatment": [
            "Cắt bỏ lá bị bệnh ở phần dưới thân",
            "Phun Mancozeb hoặc Chlorothalonil (2g/lít)",
            "Bón phân cân đối, tăng kali"
        ],
        "prevention": [
            "Luân canh 3-4 năm",
            "Tưới nhỏ giọt thay vì tưới trên cao"
        ],
        "cost": "80,000 - 150,000 VNĐ/sào",
        "timeline": "7-14 ngày"
    },
    "Tomato___healthy": {
        "severity": "Không có bệnh",
        "message": "Cây khỏe mạnh! Tiếp tục chăm sóc tốt."
    },
    "Rice___Leaf_Blast": {
        "severity": "Cao",
        "symptoms": "Đốm hình thoi màu nâu, viền vàng trên lá",
        "causes": "Nấm Pyricularia oryzae",
        "treatment": [
            "Phun Tricyclazole 75WP (0.6-0.8g/lít)",
            "Hoặc Isoprothiolane 40EC (1.5ml/lít)",
            "Phun 2-3 lần cách 7 ngày"
        ],
        "prevention": [
            "Bón phân cân đối, tránh bón đạm quá nhiều",
            "Xả nước ruộng định kỳ"
        ],
        "cost": "80,000 - 150,000 VNĐ/công",
        "timeline": "5-10 ngày"
    },
    "Rice___Brown_Spot": {
        "severity": "Trung bình",
        "symptoms": "Đốm nâu nhỏ, nhiều trên lá",
        "treatment": ["Phun Mancozeb hoặc Propiconazole"],
        "cost": "60,000 - 100,000 VNĐ/công",
        "timeline": "7-10 ngày"
    },
    "Apple___Apple_scab": {
        "severity": "Trung bình",
        "symptoms": "Đốm nâu nhung trên lá và quả",
        "treatment": [
            "Phun Mancozeb hoặc Captan",
            "Loại bỏ lá rụng nhiễm bệnh"
        ],
        "cost": "150,000 - 250,000 VNĐ",
        "timeline": "7-14 ngày"
    },
    "Potato___Early_blight": {
        "severity": "Trung bình",
        "treatment": ["Phun Mancozeb hoặc Chlorothalonil"],
        "cost": "80,000 - 150,000 VNĐ",
        "timeline": "7-10 ngày"
    },
    "Potato___Late_blight": {
        "severity": "Cao",
        "treatment": ["Phun Ridomil hoặc Mancozeb ngay lập tức"],
        "cost": "100,000 - 200,000 VNĐ",
        "timeline": "5-7 ngày"
    },
}

def load_model():
    """Load ONNX model"""
    global session, input_name, output_name
    
    # Try two possible paths
    model_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "ml_models", "models", "cnn_model.onnx")
    if not os.path.exists(model_path):
        model_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "ml_models", "cnn_model.onnx")
    
    if not os.path.exists(model_path):
        print(f"❌ Model not found: {model_path}")
        return False
    
    try:
        session = ort.InferenceSession(model_path, providers=["CPUExecutionProvider"])
        input_name = session.get_inputs()[0].name
        output_name = session.get_outputs()[0].name
        print(f"✅ Loaded model: {model_path}")
        return True
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        return False

# Initialize model on import
load_model()

@router.post("/diagnose")
async def diagnose_image(
    file: UploadFile = File(...),
    fruit: str = Form(...)
):
    """
    Diagnose plant disease from uploaded image
    
    Args:
        file: Uploaded image file (JPEG, PNG, etc.)
        fruit: Plant type selection (e.g., 'rice', 'tomato', 'apple')
    
    Returns:
        JSON with diagnosis results including disease name, confidence, treatment info
    """
    global session, input_name, output_name
    
    # Check if model is loaded
    if session is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    # Validate file type
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")
    
    try:
        # Read image bytes
        image_bytes = await file.read()
        
        # Preprocess image
        processed_image = preprocess_image_from_bytes(image_bytes)
        
        # Run inference
        outputs = session.run([output_name], {input_name: processed_image})
        
        # Handle model output with fruit key
        result_data = handle_model_output(outputs[0], fruit)
        
        # Extract disease info
        disease_name = result_data["predicted_disease"][0]
        confidence = result_data["predicted_disease"][1]
        
        # Get treatment info
        treatment_info = TREATMENT_DATABASE.get(disease_name, {
            "severity": "Unknown",
            "message": "No treatment information available for this disease."
        })
        
        # Build response
        result = {
            "success": True,
            "disease": disease_name,
            "confidence": round(confidence * 100, 2),
            "severity": treatment_info.get("severity", "Unknown"),
            "symptoms": treatment_info.get("symptoms", ""),
            "causes": treatment_info.get("causes", ""),
            "treatment": treatment_info.get("treatment", []),
            "prevention": treatment_info.get("prevention", []),
            "cost": treatment_info.get("cost", ""),
            "timeline": treatment_info.get("timeline", ""),
            "message": treatment_info.get("message", "")
        }
        
        return JSONResponse(content=result)
        
    except Exception as e:
        print(f"Error during diagnosis: {e}")
        raise HTTPException(status_code=500, detail=f"Error processing image: {str(e)}")

@router.get("/diseases")
async def list_diseases():
    """
    Get list of all supported diseases
    
    Returns:
        JSON array of disease names and their info
    """
    diseases = []
    for disease_name, info in TREATMENT_DATABASE.items():
        diseases.append({
            "name": disease_name,
            "severity": info.get("severity", "Unknown"),
            "symptoms": info.get("symptoms", "")
        })
    
    return {"diseases": diseases}

@router.get("/disease/{disease_name}")
async def get_disease_info(disease_name: str):
    """
    Get detailed information about a specific disease
    
    Args:
        disease_name: Name of the disease
    
    Returns:
        JSON with disease information
    """
    if disease_name not in TREATMENT_DATABASE:
        raise HTTPException(status_code=404, detail="Disease not found")
    
    return TREATMENT_DATABASE[disease_name]
