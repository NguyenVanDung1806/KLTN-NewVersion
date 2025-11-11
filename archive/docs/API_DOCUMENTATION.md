# 🔌 API Documentation

## Overview

**Nông Trí AI** - Plant Disease Diagnosis Application  
**Version**: 1.0.0  
**Base URL**: `http://localhost:8000`  
**Tech Stack**: FastAPI, ONNX Runtime, Gemini AI

---

## 📋 Table of Contents

1. [Web Routes](#web-routes)
2. [API Endpoints](#api-endpoints)
3. [Request/Response Formats](#requestresponse-formats)
4. [Error Handling](#error-handling)
5. [Authentication](#authentication)
6. [Rate Limits](#rate-limits)

---

## 🌐 Web Routes

### GET `/`
**Homepage - Upload Form**

Returns the main upload interface.

**Response**: HTML page with drag & drop upload

**Example**:
```bash
curl http://localhost:8000/
```

---

### GET `/guide`
**User Guide Page**

Returns usage instructions and help documentation.

**Response**: HTML page

---

### GET `/contact`
**Contact Page**

Returns contact information and support details.

**Response**: HTML page

---

### GET `/sticktree`
**Plant Discovery Page**

Returns information about plant types and diseases.

**Response**: HTML page

---

### GET `/blognews`
**Agricultural News Page**

Returns latest news and updates for farmers.

**Response**: HTML page

---

## 🔬 API Endpoints

### POST `/predict/`
**Diagnose Plant Disease**

Upload an image and get disease diagnosis with confidence scores.

**Content-Type**: `multipart/form-data`

**Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `fruit` | string | Yes | Plant type (rice, tomato, apple, etc.) |
| `file` | file | Yes | Image file (JPEG, PNG) |

**Supported Plant Types**:
- `rice` - Lúa
- `tomato` - Cà chua
- `apple` - Táo
- `strawberry` - Dâu tây
- `potato` - Khoai tây
- `durian` - Sầu riêng
- `corn` - Ngô
- `banana` - Chuối
- `grape` - Nho
- `pepper` - Ớt chuông
- `mango` - Xoài lá
- `mango_Fruit` - Xoài trái
- `orange` - Cam
- `peach` - Đào

**Example Request**:
```bash
curl -X POST http://localhost:8000/predict/ \
  -F "fruit=tomato" \
  -F "file=@tomato_leaf.jpg"
```

**Success Response**: HTML page with diagnosis results

**Error Response**:
```html
<!-- HTML page with error message -->
<p class="error">Model is loading, please try again shortly.</p>
```

**Possible Errors**:
- Model not loaded
- Invalid file type (must be image)
- Empty file
- Unsupported plant type

---

### GET `/api/v1/treatment`
**Get AI Treatment Recommendation**

Generate treatment plan using Gemini AI based on diagnosed disease.

**Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `disease` | string | Yes | Disease name from diagnosis |
| `plant` | string | Yes | Plant type |
| `confidence` | float | Yes | Confidence percentage (0-100) |

**Example Request**:
```bash
curl "http://localhost:8000/api/v1/treatment?disease=Tomato___Late_blight&plant=Tomato&confidence=94.5"
```

**Success Response**:
```html
<div class="prose max-w-none">
    <div class="mb-4 p-4 bg-yellow-50 border-l-4 border-yellow-400 rounded-lg">
        <p class="text-sm text-yellow-800 font-medium">
            ⚠️ Đây là tư vấn từ AI. Nên tham khảo thêm ý kiến chuyên gia.
        </p>
    </div>
    
    <div class="space-y-3 text-gray-700">
        🔴 MỨC ĐỘ NGHIÊM TRỌNG
        Cao - Cần xử lý ngay lập tức
        
        💊 CÁCH ĐIỀU TRỊ
        • Loại bỏ lá và cành bị bệnh
        • Phun Mancozeb 80WP (2-3g/lít)
        • Phun 2-3 lần cách 7-10 ngày
        
        ⏰ THỜI GIAN ĐIỀU TRỊ
        • Cải thiện sau 5-7 ngày
        • Hoàn toàn sau 2-3 tuần
        
        💰 CHI PHÍ ƯỚC TÍNH
        100,000 - 200,000 VNĐ/sào
        
        ⚠️ LƯU Ý QUAN TRỌNG
        • Không phun khi trời mưa
        • Thời gian cách ly: 7 ngày
        
        🛡️ PHÒNG NGỪA
        • Chọn giống kháng bệnh
        • Tránh tưới nước buổi tối
    </div>
</div>
```

**Error Response** (API failure):
```html
<div>
    ⚠️ Không thể kết nối AI, đây là hướng dẫn cơ bản:
    
    💊 Điều trị:
    • [Basic treatment info from knowledge base]
    
    💰 Chi phí: 100,000-200,000 VNĐ
</div>
```

---

### POST `/api/v1/chat`
**Chat with AI Assistant**

Ask follow-up questions about disease treatment.

**Content-Type**: `application/x-www-form-urlencoded`

**Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `disease` | string | Yes | Disease name |
| `plant` | string | Yes | Plant type |
| `confidence` | float | Yes | Confidence percentage |
| `message` | string | Yes | User's question |

**Example Request**:
```bash
curl -X POST http://localhost:8000/api/v1/chat \
  -d "disease=Tomato___Late_blight" \
  -d "plant=Tomato" \
  -d "confidence=94.5" \
  -d "message=Thuốc này mua ở đâu?"
```

**Success Response**:
```html
<!-- User Message -->
<div class="flex gap-3 mb-4 justify-end">
    <div class="bg-blue-100 rounded-2xl rounded-tr-none p-4 shadow-sm max-w-md">
        <p class="text-gray-800 text-sm">Thuốc này mua ở đâu?</p>
    </div>
    <div class="w-10 h-10 bg-gray-400 rounded-full flex items-center justify-center text-white text-xs font-bold">U</div>
</div>

<!-- AI Response -->
<div class="flex gap-3 mb-4">
    <div class="w-10 h-10 bg-blue-500 rounded-full flex items-center justify-center text-white text-xs font-bold">AI</div>
    <div class="bg-white rounded-2xl rounded-tl-none p-4 shadow-md border border-blue-100 max-w-md">
        <p class="text-gray-800 text-sm leading-relaxed">
            💊 Bạn có thể mua Mancozeb 80WP tại:
            • Cửa hàng thuốc BVTV
            • Hợp tác xã nông nghiệp
            • Đại lý phân bón địa phương
            
            Giá tham khảo: 40,000-60,000đ/gói 500g
        </p>
    </div>
</div>
```

---

### GET `/test-ai`
**Test Gemini AI Connection**

Internal endpoint to verify Gemini API is working.

**Example Request**:
```bash
curl http://localhost:8000/test-ai
```

**Success Response**:
```json
{
    "status": "success",
    "message": "Xin chào từ Gemini AI!",
    "model": "gemini-1.5-flash"
}
```

**Error Response**:
```json
{
    "status": "error",
    "message": "GEMINI_API_KEY not configured. Please update .env file"
}
```

---

## 📊 Request/Response Formats

### Disease Name Format

Disease names follow the pattern: `PlantName___DiseaseName`

Examples:
- `Tomato___Late_blight`
- `Rice___Leaf_Blast`
- `Apple___Apple_scab`
- `Potato___healthy`

### Confidence Score

Float value between 0 and 100 representing percentage.
- High confidence: ≥ 80%
- Medium confidence: 60-79%
- Low confidence: < 60%

---

## ❌ Error Handling

### Common Errors

**1. Model Not Loaded**
```
Error: "Model is loading, please try again shortly."
Solution: Wait a few seconds and retry
```

**2. Invalid File Type**
```
Error: "File phải là ảnh (JPEG/PNG/...)."
Solution: Upload JPEG or PNG image only
```

**3. Empty File**
```
Error: "Ảnh trống hoặc tải lên thất bại."
Solution: Check file is not corrupted and try again
```

**4. Invalid Plant Type**
```
Error: "Fruit key 'xyz' not in mappings"
Solution: Use one of the supported plant types
```

**5. API Key Not Configured**
```
Error: "GEMINI_API_KEY not configured"
Solution: Add GEMINI_API_KEY to .env file
```

**6. Gemini API Error**
```
Error: "Xin lỗi, tôi không thể trả lời lúc này."
Solution: Check API quota, wait a moment, retry
```

---

## 🔐 Authentication

Currently, no authentication is required for any endpoints.

**Future Enhancement**: Add API key authentication for production use.

---

## ⚡ Rate Limits

### Gemini AI Limits (Free Tier):
- **gemini-1.5-flash**: 15 requests per minute
- **gemini-1.5-pro**: 2 requests per minute

### Application Limits:
- No application-level rate limiting currently implemented
- Recommended: Add rate limiting for production deployment

---

## 🔧 Environment Variables

Required environment variables in `.env`:

```env
# Gemini AI API Key
GEMINI_API_KEY=your-actual-gemini-api-key-here

# Model Path (optional, defaults to models/cnn_model.onnx)
MODEL_PATH=models/cnn_model.onnx

# Log Level (optional, defaults to INFO)
LOG_LEVEL=INFO
```

---

## 📝 Treatment Knowledge Base

The application includes a built-in knowledge base for common diseases:

**Diseases Covered**:
1. Tomato___Late_blight
2. Tomato___Early_blight
3. Tomato___healthy
4. Rice___Leaf_Blast
5. Rice___Brown_Spot
6. Apple___Apple_scab
7. Potato___Early_blight
8. Potato___Late_blight

Each entry includes:
- Severity level
- Symptoms
- Treatment steps
- Prevention methods
- Cost estimates (VND)
- Timeline

---

## 🧪 Testing

### Test Disease Diagnosis:
```bash
# Upload test image
curl -X POST http://localhost:8000/predict/ \
  -F "fruit=tomato" \
  -F "file=@test_images/tomato_late_blight.jpg"
```

### Test Treatment Generation:
```bash
# Get treatment recommendation
curl "http://localhost:8000/api/v1/treatment?disease=Tomato___Late_blight&plant=Tomato&confidence=94.5"
```

### Test Chat:
```bash
# Ask AI a question
curl -X POST http://localhost:8000/api/v1/chat \
  -d "disease=Tomato___Late_blight" \
  -d "plant=Tomato" \
  -d "confidence=94.5" \
  -d "message=Có cách tự nhiên không?"
```

---

## 🚀 Deployment

### Docker Deployment:
```bash
# Build image
docker build -t plant-disease-app .

# Run container
docker run -d -p 8000:8000 \
  -e GEMINI_API_KEY=your-key-here \
  plant-disease-app
```

### Production Recommendations:
1. Add HTTPS/SSL
2. Implement rate limiting
3. Add authentication
4. Set up monitoring
5. Configure CORS properly
6. Add request logging
7. Set up error tracking (Sentry)

---

## 📞 Support

For API issues or questions:
- Email: support@nongtri.vn
- Documentation: README.md
- Source Code: GitHub repository

---

## 📄 License

Proprietary - Nông Trí AgriTech © 2025

---

**Last Updated**: November 11, 2025  
**API Version**: 1.0.0
