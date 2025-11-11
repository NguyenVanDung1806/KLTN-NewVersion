import os
import numpy as np
import onnxruntime as ort
from fastapi import FastAPI, File, UploadFile, Form, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import uvicorn
import httpx
from datetime import datetime

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

# Import Gemini AI
import google.generativeai as genai

from utils.inference_utils import (
    preprocess_image_from_bytes,
    handle_model_output,
)

# -----------------------------------------------------------------------------
# 1) FASTAPI APP & TEMPLATES
# -----------------------------------------------------------------------------
app = FastAPI(
    title="Plant Disease Diagnosis",
    description="Upload an image to diagnose plant disease.",
    version="1.0.0",
)

# static  →  /static/…
app.mount("/static", StaticFiles(directory="static"), name="static")

# templates  →  templates/*.html
templates = Jinja2Templates(directory="templates")

# -----------------------------------------------------------------------------
# 2) CONFIGURE GEMINI AI & WEATHER API
# -----------------------------------------------------------------------------
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY and GEMINI_API_KEY != "your-gemini-api-key-here":
    genai.configure(api_key=GEMINI_API_KEY)
    print("✅ Gemini AI configured")
else:
    print("⚠️  GEMINI_API_KEY not found in .env file")

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
if OPENWEATHER_API_KEY and OPENWEATHER_API_KEY != "your-openweather-api-key-here":
    print("✅ OpenWeatherMap API configured")
else:
    print("⚠️  OPENWEATHER_API_KEY not found in .env file")

# -----------------------------------------------------------------------------
# 3) TREATMENT KNOWLEDGE BASE
# -----------------------------------------------------------------------------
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
        "treatment": [
            "Cắt bỏ lá bị bệnh ở phần dưới thân",
            "Phun Mancozeb hoặc Chlorothalonil (2g/lít)",
            "Bón phân cân đối, tăng kali"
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

# -----------------------------------------------------------------------------
# 4) LOAD ONNX MODEL (nếu có)
# -----------------------------------------------------------------------------
ONNX_MODEL_PATH = os.getenv("MODEL_PATH", "models/cnn_model.onnx")
session = input_name = output_name = None


@app.on_event("startup")
def load_model() -> None:
    """Load ONNX model một lần khi khởi động server."""
    global session, input_name, output_name

    if not os.path.exists(ONNX_MODEL_PATH):
        print("❌ Model not found:", ONNX_MODEL_PATH)
        return

    session = ort.InferenceSession(
        ONNX_MODEL_PATH, providers=["CPUExecutionProvider"]
    )
    input_name = session.get_inputs()[0].name
    output_name = session.get_outputs()[0].name
    print("✅ Loaded model:", ONNX_MODEL_PATH)


@app.on_event("shutdown")
def cleanup() -> None:
    """Đóng session khi FastAPI dừng lại."""
    global session
    session = None
    print("🛑 Session closed")


# -----------------------------------------------------------------------------
# 4) ROUTES
# -----------------------------------------------------------------------------

@app.get("/test-ai")
async def test_ai():
    """Test Gemini AI API connection"""
    try:
        if not GEMINI_API_KEY or GEMINI_API_KEY == "your-gemini-api-key-here":
            return JSONResponse(
                status_code=500,
                content={
                    "status": "error",
                    "message": "GEMINI_API_KEY not configured. Please update .env file"
                }
            )
        
        # Test with Gemini
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content("Say 'Hello from Gemini AI!' in Vietnamese")
        
        return JSONResponse(content={
            "status": "success",
            "message": response.text,
            "model": "gemini-1.5-flash"
        })
        
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={
                "status": "error",
                "message": str(e)
            }
        )


@app.get("/api/v1/treatment")
async def generate_treatment(
    disease: str,
    plant: str,
    confidence: float
):
    """Generate AI treatment recommendation using Gemini"""
    
    # Get base knowledge from database
    treatment_info = TREATMENT_DATABASE.get(disease, {})
    
    # Build detailed prompt for Gemini
    prompt = f"""
Bạn là chuyên gia nông nghiệp Việt Nam với 20 năm kinh nghiệm.

THÔNG TIN BỆNH PHÁT HIỆN:
- Loại cây: {plant}
- Bệnh: {disease}
- Độ tin cậy AI: {confidence}%

KIẾN THỨC CƠ BẢN:
{treatment_info if treatment_info else "Không có dữ liệu chi tiết"}

HÃY TẠO PHÁC ĐỒ ĐIỀU TRỊ CHI TIẾT bằng tiếng Việt, theo cấu trúc sau:

🔴 MỨC ĐỘ NGHIÊM TRỌNG
- Đánh giá mức độ nguy hiểm
- Có cần xử lý gấp không?

💊 CÁCH ĐIỀU TRỊ
- Các bước cụ thể cần làm ngay
- Thuốc nên dùng (tên thương mại ở Việt Nam)
- Liều lượng và cách pha
- Tần suất phun/bón
- Thời điểm tốt nhất trong ngày

⏰ THỜI GIAN ĐIỀU TRỊ
- Bao lâu thấy cải thiện
- Tổng thời gian điều trị

💰 CHI PHÍ ƯỚC TÍNH
- Giá thuốc
- Công lao động
- Tổng chi phí/diện tích

⚠️ LƯU Ý QUAN TRỌNG
- Điều cần tránh
- Thời gian cách ly trước thu hoạch
- An toàn khi sử dụng thuốc

🛡️ PHÒNG NGỪA
- Cách ngăn bệnh tái phát
- Chăm sóc dài hạn

Viết NGẮN GỌN, THỰC TẾ, dễ hiểu cho nông dân. Dùng emoji để dễ đọc.
Chỉ đưa thông tin chắc chắn, nếu không biết thì nói thẳng.
"""

    try:
        if not GEMINI_API_KEY or GEMINI_API_KEY == "your-gemini-api-key-here":
            # Fallback to basic knowledge if API not configured
            if treatment_info:
                response_text = f"""
🔴 **Mức độ**: {treatment_info.get('severity', 'Không rõ')}

💊 **Cách điều trị**:
{"<br>".join(f"• {t}" for t in treatment_info.get('treatment', ['Vui lòng tham khảo chuyên gia']))}

💰 **Chi phí**: {treatment_info.get('cost', 'Chưa xác định')}

⏰ **Thời gian**: {treatment_info.get('timeline', '7-14 ngày')}

🛡️ **Phòng ngừa**:
{"<br>".join(f"• {p}" for p in treatment_info.get('prevention', ['Theo dõi thường xuyên']))}

⚠️ **Lưu ý**: Đây là thông tin cơ bản. Nên tham khảo chuyên gia địa phương.
"""
            else:
                response_text = "⚠️ Không có thông tin chi tiết về bệnh này. Vui lòng liên hệ chuyên gia nông nghiệp địa phương."
        
        else:
            # Use Gemini AI
            model = genai.GenerativeModel('gemini-1.5-flash')
            response = model.generate_content(prompt)
            response_text = response.text
    
    except Exception as e:
        print(f"Gemini API Error: {e}")
        # Fallback to basic info
        if treatment_info:
            response_text = f"""
⚠️ Không thể kết nối AI, đây là hướng dẫn cơ bản:

💊 **Điều trị**:
{"<br>".join(f"• {t}" for t in treatment_info.get('treatment', ['Liên hệ chuyên gia']))}

💰 **Chi phí**: {treatment_info.get('cost', 'Chưa rõ')}

⏰ **Thời gian**: {treatment_info.get('timeline', '7-14 ngày')}
"""
        else:
            response_text = "❌ Lỗi kết nối. Vui lòng thử lại sau."
    
    # Format as HTML
    html = f"""
    <div class="prose max-w-none">
        <div class="mb-4 p-4 bg-yellow-50 border-l-4 border-yellow-400 rounded-lg">
            <p class="text-sm text-yellow-800 font-medium flex items-center gap-2">
                <span class="text-lg">⚠️</span>
                <span>Đây là tư vấn từ AI. Nên tham khảo thêm ý kiến chuyên gia địa phương.</span>
            </p>
        </div>
        
        <div class="space-y-3 text-gray-700 leading-relaxed" style="white-space: pre-line;">
            {response_text}
        </div>
        
        <div class="mt-6 flex gap-3">
            <button class="px-4 py-2 bg-green-100 text-green-700 rounded-lg hover:bg-green-200 transition text-sm font-medium">
                👍 Hữu ích
            </button>
            <button class="px-4 py-2 bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200 transition text-sm font-medium">
                👎 Chưa rõ
            </button>
        </div>
    </div>
    """
    
    return HTMLResponse(html)


@app.post("/api/v1/chat")
async def chat_message(
    request: Request,
    disease: str = Form(...),
    plant: str = Form(...),
    confidence: float = Form(...),
    message: str = Form(...)
):
    """Handle follow-up questions from user"""
    
    system_context = f"""
Bạn là trợ lý AI chuyên về bệnh cây trồng ở Việt Nam.

NGỮ CẢNH HIỆN TẠI:
- Nông dân vừa phát hiện bệnh: {disease}
- Loại cây: {plant}
- Độ tin cậy chẩn đoán: {confidence}%

HƯỚNG DẪN TRẢ LỜI:
- Trả lời NGẮN GỌN (2-4 câu), trực tiếp vào vấn đề
- THỰC TẾ, phù hợp điều kiện Việt Nam
- Nếu hỏi về thuốc, đưa tên thương mại ở VN
- Nếu không chắc, khuyên hỏi chuyên gia
- Dùng emoji để thân thiện
- Tránh dài dòng, đi thẳng vào câu trả lời
"""
    
    try:
        if not GEMINI_API_KEY or GEMINI_API_KEY == "your-gemini-api-key-here":
            ai_answer = "⚠️ Chức năng chat cần cấu hình GEMINI_API_KEY. Vui lòng liên hệ quản trị viên hoặc tham khảo chuyên gia địa phương."
        else:
            model = genai.GenerativeModel('gemini-1.5-flash')
            response = model.generate_content(f"{system_context}\n\nCâu hỏi: {message}")
            ai_answer = response.text
    
    except Exception as e:
        print(f"Chat API Error: {e}")
        ai_answer = "❌ Xin lỗi, tôi không thể trả lời lúc này. Vui lòng thử lại sau hoặc liên hệ chuyên gia."
    
    # Return HTML with both user message and AI response
    html = f"""
    <!-- User Message -->
    <div class="flex gap-3 mb-4 justify-end">
        <div class="bg-blue-100 rounded-2xl rounded-tr-none p-4 shadow-sm max-w-md">
            <p class="text-gray-800 text-sm">{message}</p>
        </div>
        <div class="w-10 h-10 bg-gray-400 rounded-full flex items-center justify-center text-white text-xs font-bold flex-shrink-0">
            U
        </div>
    </div>
    
    <!-- AI Response -->
    <div class="flex gap-3 mb-4">
        <div class="w-10 h-10 bg-blue-500 rounded-full flex items-center justify-center text-white text-xs font-bold flex-shrink-0">
            AI
        </div>
        <div class="bg-white rounded-2xl rounded-tl-none p-4 shadow-md border border-blue-100 max-w-md">
            <p class="text-gray-800 text-sm leading-relaxed" style="white-space: pre-line;">{ai_answer}</p>
        </div>
    </div>
    """
    
    return HTMLResponse(html)


@app.post("/api/v1/chatbot")
async def chatbot_api(question: str = Form(...)):
    """
    API endpoint for standalone chatbot page.
    Returns JSON with AI response.
    """
    try:
        if not GEMINI_API_KEY or GEMINI_API_KEY == "your-gemini-api-key-here":
            return JSONResponse({
                "response": "⚠️ Chức năng chatbot cần cấu hình GEMINI_API_KEY. Vui lòng liên hệ quản trị viên."
            })
        
        # System context for agricultural chatbot
        system_context = """
Bạn là trợ lý AI chuyên về nông nghiệp Việt Nam, đặc biệt về:
- Bệnh cây trồng (lúa, cà chua, táo, dâu tây, khoai tây, v.v.)
- Phương pháp điều trị và phòng ngừa
- Kỹ thuật canh tác
- Bón phân, tưới nước
- Sâu bệnh và cách xử lý

HƯỚNG DẪN TRẢ LỜI:
- Trả lời NGẮN GỌN (3-5 câu), dễ hiểu
- THỰC TẾ với điều kiện Việt Nam
- Đưa tên thuốc thương mại ở VN nếu cần
- Dùng emoji để thân thiện (🌱 💊 🛡️ 🌾)
- Nếu không chắc chắn, khuyên hỏi chuyên gia
- Trả lời bằng tiếng Việt
- Sử dụng <br><br> để xuống dòng giữa các đoạn

Ví dụ câu trả lời tốt:
"🌾 Bệnh đạo ôn lúa thường xuất hiện khi:<br><br>• Nhiệt độ 25-28°C, độ ẩm cao<br>• Bón đạm quá nhiều<br>• Mưa kéo dài<br><br>💊 Phòng trừ: Phun Tricyclazole 75WP (0.6-0.8g/lít) khi thấy triệu chứng đầu tiên."
"""
        
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(f"{system_context}\n\nCâu hỏi: {question}")
        ai_answer = response.text
        
        return JSONResponse({
            "response": ai_answer
        })
    
    except Exception as e:
        print(f"Chatbot API Error: {e}")
        return JSONResponse({
            "response": "❌ Xin lỗi, tôi không thể trả lời lúc này. Vui lòng thử lại sau."
        })


@app.post("/api/v1/weather")
async def weather_api(location: str = Form(...)):
    """
    Weather API endpoint using OpenWeatherMap.
    Returns current weather, forecast, and farming advice.
    """
    try:
        if not OPENWEATHER_API_KEY or OPENWEATHER_API_KEY == "your-openweather-api-key-here":
            return JSONResponse({
                "error": "Chức năng thời tiết cần cấu hình OPENWEATHER_API_KEY. Vui lòng đăng ký tại https://openweathermap.org/api"
            })
        
        # Call OpenWeatherMap API for current weather
        async with httpx.AsyncClient() as client:
            # Current weather
            current_url = f"https://api.openweathermap.org/data/2.5/weather?q={location},VN&appid={OPENWEATHER_API_KEY}&units=metric&lang=vi"
            current_response = await client.get(current_url)
            
            if current_response.status_code != 200:
                return JSONResponse({
                    "error": f"Không tìm thấy thành phố '{location}'. Vui lòng thử lại với tên khác."
                })
            
            current_data = current_response.json()
            
            # 5-day forecast
            lat = current_data['coord']['lat']
            lon = current_data['coord']['lon']
            forecast_url = f"https://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&appid={OPENWEATHER_API_KEY}&units=metric&lang=vi"
            forecast_response = await client.get(forecast_url)
            forecast_data = forecast_response.json()
        
        # Parse current weather
        current_weather = {
            "name": current_data['name'],
            "temp": current_data['main']['temp'],
            "feels_like": current_data['main']['feels_like'],
            "humidity": current_data['main']['humidity'],
            "description": current_data['weather'][0]['description'],
            "wind_speed": current_data['wind']['speed'],
            "visibility": current_data.get('visibility', 10000)
        }
        
        # Parse forecast (get one per day, around noon)
        forecast_list = []
        seen_dates = set()
        for item in forecast_data['list']:
            date_str = item['dt_txt'].split(' ')[0]
            if date_str not in seen_dates and len(forecast_list) < 5:
                seen_dates.add(date_str)
                # Format date to Vietnamese
                dt = datetime.fromisoformat(item['dt_txt'])
                day_name = ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN'][dt.weekday()]
                
                forecast_list.append({
                    "date": f"{day_name} {dt.day}/{dt.month}",
                    "temp": item['main']['temp'],
                    "humidity": item['main']['humidity'],
                    "description": item['weather'][0]['description']
                })
        
        # Generate farming advice based on weather
        farming_advice = []
        
        temp = current_weather['temp']
        humidity = current_weather['humidity']
        description = current_weather['description'].lower()
        
        # Temperature advice
        if temp > 35:
            farming_advice.append({
                "icon": "🔥",
                "title": "Nhiệt độ cao",
                "description": "Tưới nước nhiều hơn, che chắn cho cây non. Tránh phun thuốc vào giữa trưa."
            })
        elif temp < 15:
            farming_advice.append({
                "icon": "❄️",
                "title": "Nhiệt độ thấp",
                "description": "Che phủ cây nhạy cảm. Giảm tưới nước để tránh thối rễ."
            })
        else:
            farming_advice.append({
                "icon": "✅",
                "title": "Nhiệt độ lý tưởng",
                "description": f"Nhiệt độ {round(temp)}°C phù hợp cho hầu hết cây trồng."
            })
        
        # Humidity advice
        if humidity > 80:
            farming_advice.append({
                "icon": "💧",
                "title": "Độ ẩm cao",
                "description": "Nguy cơ bệnh nấm cao. Tăng cường thông gió, hạn chế tưới nước."
            })
        elif humidity < 40:
            farming_advice.append({
                "icon": "🏜️",
                "title": "Độ ẩm thấp",
                "description": "Tưới nước đều đặn, phun sương cho lá vào buổi sáng."
            })
        
        # Rain advice
        if 'rain' in description or 'mưa' in description:
            farming_advice.append({
                "icon": "☔",
                "title": "Có mưa",
                "description": "Hoãn phun thuốc. Kiểm tra hệ thống thoát nước. Tránh bón phân trước mưa."
            })
        
        # Wind advice
        if current_weather['wind_speed'] > 7:
            farming_advice.append({
                "icon": "💨",
                "title": "Gió mạnh",
                "description": "Chống đỡ cây cao, hoãn phun thuốc. Kiểm tra giàn leo."
            })
        
        # Sunny advice
        if 'clear' in description or 'nắng' in description:
            farming_advice.append({
                "icon": "☀️",
                "title": "Trời nắng",
                "description": "Thời điểm tốt để phơi rơm, làm đất. Tưới vào sáng sớm hoặc chiều mát."
            })
        
        # Default advice if none matched
        if not farming_advice:
            farming_advice.append({
                "icon": "🌾",
                "title": "Thời tiết ổn định",
                "description": "Tiếp tục chăm sóc cây trồng theo lịch thường nhật."
            })
        
        return JSONResponse({
            "current": current_weather,
            "forecast": forecast_list,
            "farming_advice": farming_advice
        })
    
    except Exception as e:
        print(f"Weather API Error: {e}")
        return JSONResponse({
            "error": f"Lỗi khi lấy dữ liệu thời tiết: {str(e)}"
        })


@app.get("/", response_class=HTMLResponse)
async def homepage(request: Request):
    """Trang chủ → biểu mẫu upload."""
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/guide", response_class=HTMLResponse)
async def guide(request: Request):
    """
    Trang hướng dẫn sử dụng.
    Chỉ cần truyền 'request' để Jinja2 có thể gọi request.url_for().
    """
    return templates.TemplateResponse("guide.html", {"request": request})

@app.get("/contact", response_class=HTMLResponse)
async def contact(request: Request):
    """Trang liên hệ"""
    return templates.TemplateResponse("contact.html", {"request": request})

@app.get("/sticktree", response_class=HTMLResponse)
async def sticktree(request: Request):
    """Trang khám phá cây trồng"""
    return templates.TemplateResponse("sticktree.html", {"request": request})

@app.get("/blognews", response_class=HTMLResponse)
async def blognews(request: Request):
    """Trang tin tức nông nghiệp"""
    return templates.TemplateResponse("blognews.html", {"request": request})

@app.get("/chatbot", response_class=HTMLResponse)
async def chatbot_page(request: Request):
    """Trang chatbot AI"""
    return templates.TemplateResponse("chatbot.html", {"request": request})

@app.get("/weather", response_class=HTMLResponse)
async def weather_page(request: Request):
    """Trang thời tiết nông nghiệp"""
    return templates.TemplateResponse("weather.html", {"request": request})

@app.post("/predict/", response_class=HTMLResponse)
async def predict_form(
    request: Request,
    fruit: str = Form(...),
    file: UploadFile = File(...),
):
    """Nhận file ảnh, chạy model và trả kết quả."""
    try:
        if session is None:
            raise RuntimeError("Model is loading, please try again shortly.")

        if not file.content_type.startswith("image/"):
            raise ValueError("File phải là ảnh (JPEG/PNG/...).")

        img_bytes = await file.read()
        if not img_bytes:
            raise ValueError("Ảnh trống hoặc tải lên thất bại.")

        tensor = preprocess_image_from_bytes(img_bytes)
        outputs = session.run([output_name], {input_name: tensor})
        result = handle_model_output(outputs[0], fruit_key=fruit)

        # Sort probabilities for display
        all_probabilities = sorted(
            result["probabilities"].items(),
            key=lambda x: x[1],
            reverse=True
        )

        return templates.TemplateResponse(
            "result.html",
            {
                "request": request,
                "plant_type": result["plant_type"],
                "predicted_disease": result["predicted_disease"][0],
                "confidence": result["predicted_disease"][1],
                "probabilities": result["probabilities"],
                "all_probabilities": all_probabilities,
                "error": None,
            },
        )

    except Exception as exc:
        # Hiển thị lỗi trên cùng template
        return templates.TemplateResponse(
            "result.html",
            {"request": request, "error": str(exc)},
        )


# -----------------------------------------------------------------------------
# 5) DEBUG SERVER (python main.py)
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)