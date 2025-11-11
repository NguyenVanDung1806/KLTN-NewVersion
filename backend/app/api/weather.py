"""
Weather API Router
Handles weather forecasting and farming advice using OpenWeatherMap
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import httpx
import os
from datetime import datetime
from typing import List, Dict

router = APIRouter()

# Configure OpenWeatherMap API
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
if OPENWEATHER_API_KEY and OPENWEATHER_API_KEY != "your-openweather-api-key-here":
    print("✅ OpenWeatherMap API configured")
else:
    print("⚠️  OPENWEATHER_API_KEY not configured")

class WeatherRequest(BaseModel):
    """Weather request model"""
    location: str

class ForecastDay(BaseModel):
    """Forecast for a single day"""
    date: str
    temp: float
    humidity: int
    description: str

class FarmingAdvice(BaseModel):
    """Farming advice item"""
    icon: str
    title: str
    description: str

class WeatherResponse(BaseModel):
    """Weather response model"""
    current: Dict
    forecast: List[ForecastDay]
    farming_advice: List[FarmingAdvice]

@router.post("/forecast", response_model=WeatherResponse)
async def get_weather(request: WeatherRequest):
    """
    Get weather forecast and farming advice for a location
    
    Args:
        request: WeatherRequest with location field
    
    Returns:
        WeatherResponse with current weather, forecast, and farming advice
    """
    if not OPENWEATHER_API_KEY or OPENWEATHER_API_KEY == "your-openweather-api-key-here":
        raise HTTPException(
            status_code=503,
            detail="Weather service not configured. OPENWEATHER_API_KEY missing."
        )
    
    try:
        async with httpx.AsyncClient() as client:
            # Get current weather
            current_url = f"https://api.openweathermap.org/data/2.5/weather?q={request.location},VN&appid={OPENWEATHER_API_KEY}&units=metric&lang=vi"
            current_response = await client.get(current_url)
            
            if current_response.status_code != 200:
                raise HTTPException(
                    status_code=404,
                    detail=f"City '{request.location}' not found"
                )
            
            current_data = current_response.json()
            
            # Get 5-day forecast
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
        
        # Parse forecast (one per day)
        forecast_list = []
        seen_dates = set()
        for item in forecast_data['list']:
            date_str = item['dt_txt'].split(' ')[0]
            if date_str not in seen_dates and len(forecast_list) < 5:
                seen_dates.add(date_str)
                dt = datetime.fromisoformat(item['dt_txt'])
                day_name = ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN'][dt.weekday()]
                
                forecast_list.append({
                    "date": f"{day_name} {dt.day}/{dt.month}",
                    "temp": item['main']['temp'],
                    "humidity": item['main']['humidity'],
                    "description": item['weather'][0]['description']
                })
        
        # Generate farming advice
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
        
        # Default advice
        if not farming_advice:
            farming_advice.append({
                "icon": "🌾",
                "title": "Thời tiết ổn định",
                "description": "Tiếp tục chăm sóc cây trồng theo lịch thường nhật."
            })
        
        return WeatherResponse(
            current=current_weather,
            forecast=forecast_list,
            farming_advice=farming_advice
        )
    
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=str(e))
    except Exception as e:
        print(f"Weather API Error: {e}")
        raise HTTPException(status_code=500, detail="Error fetching weather data")

@router.get("/cities")
async def get_popular_cities():
    """
    Get list of popular cities in Vietnam
    
    Returns:
        List of city names
    """
    cities = [
        "Ha Noi",
        "Ho Chi Minh",
        "Da Nang",
        "Can Tho",
        "Hai Phong",
        "Nha Trang",
        "Hue",
        "Vung Tau",
        "Bien Hoa",
        "Buon Ma Thuot",
        "Phan Thiet",
        "Da Lat"
    ]
    return {"cities": cities}
