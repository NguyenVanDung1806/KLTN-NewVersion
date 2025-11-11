# 🎯 Implementation Plan - 4 Phases

## ✅ PHASE 1: Fix Docker .env Issue [COMPLETED]

### Problem:
- `.env` file not copied to Docker container
- API key not loaded in Docker

### Solution:
- ✅ Updated `Dockerfile` to copy `.env` file
- ✅ Updated `use.txt` with simpler commands
- ✅ Now API key loads automatically from .env file

### Test:
```bash
docker build -t plant_disease_app .
docker run -d -p 8000:8000 --name plant_diagnosis plant_disease_app
docker logs plant_diagnosis  # Should see "✅ Gemini AI configured"
```

---

## 🔄 PHASE 2: Synchronize All Templates [IN PROGRESS]

### Problem:
Current templates have inconsistent designs:
- **index.html**: ✅ Modern Tailwind + Alpine.js + HTMX
- **result.html**: ✅ Modern Tailwind + Alpine.js + HTMX  
- **guide.html**: ❌ Old inline CSS, no Tailwind
- **contact.html**: ❌ Old inline CSS, no Tailwind
- **sticktree.html**: ❌ Old inline CSS, no Tailwind
- **blognews.html**: ❌ Old inline CSS, no Tailwind

### Required Layout (from index.html):
```html
- Tailwind CSS CDN
- HTMX CDN
- Alpine.js CDN
- Gradient background: bg-gradient-to-br from-green-50 via-emerald-50 to-teal-50
- Modern navbar with:
  - Logo: 🌱 Nông Trí AI
  - Desktop links (>= md)
  - Mobile hamburger menu (< md)
  - Alpine.js reactive menu
- Footer: white/90 backdrop-blur-md
```

### Tasks:
1. ✅ Create base navigation template
2. ⏳ Update guide.html
3. ⏳ Update contact.html
4. ⏳ Update sticktree.html
5. ⏳ Update blognews.html

---

## 🤖 PHASE 3: Create Dedicated Chatbot Page

### Requirements:
- Page URL: `/chatbot`
- Use same layout as index.html
- Full-page chat interface
- Features:
  - Welcome message
  - Chat history display
  - Input field with send button
  - Quick suggestion buttons
  - Auto-scroll to latest message
  - Loading indicators

### Implementation:
1. Add route in `main.py`:
   ```python
   @app.get("/chatbot")
   async def chatbot_page(request: Request):
       return templates.TemplateResponse("chatbot.html", {"request": request})
   
   @app.post("/api/v1/chatbot")
   async def chatbot_api(question: str = Form(...)):
       # Use Gemini AI to generate response
       return {"response": "..."}
   ```

2. Create `templates/chatbot.html`:
   - Same header/footer as index.html
   - Chat interface in main content area
   - Use Alpine.js for chat state
   - Use HTMX for API calls

3. Add chatbot link to navigation

---

## 🌤️ PHASE 4: Create Weather Page

### Requirements:
- Page URL: `/weather`
- Use same layout as index.html
- Weather check interface
- Features:
  - Location search (city name or coordinates)
  - Current weather display
  - 5-day forecast
  - Weather icon/emoji
  - Temperature, humidity, wind speed
  - Farming recommendations based on weather

### API Choice:
**OpenWeatherMap API** (Free tier: 1000 calls/day)
- Sign up: https://openweathermap.org/api
- Get API key
- Add to `.env` file: `OPENWEATHER_API_KEY=your-key`

### Implementation:
1. Add to `requirements.txt`:
   ```
   httpx  # For API calls
   ```

2. Add routes in `main.py`:
   ```python
   @app.get("/weather")
   async def weather_page(request: Request):
       return templates.TemplateResponse("weather.html", {"request": request})
   
   @app.post("/api/v1/weather")
   async def weather_api(location: str = Form(...)):
       # Call OpenWeatherMap API
       # Return weather data
       return {"temperature": "...", "condition": "...", ...}
   ```

3. Create `templates/weather.html`:
   - Same header/footer
   - Location search form
   - Weather display card
   - Forecast cards
   - Farming recommendations

4. Add farming advice based on weather:
   ```python
   def get_farming_advice(weather_data):
       if weather_data['temp'] > 35:
           return "Cảnh báo: Nhiệt độ cao, tưới nước nhiều hơn"
       elif weather_data['rain'] > 0:
           return "Có mưa, tránh phun thuốc"
       # etc...
   ```

---

## 📋 Progress Tracking

| Phase | Status | Progress |
|-------|--------|----------|
| Phase 1: Docker Fix | ✅ Complete | 100% |
| Phase 2: Sync Templates | 🔄 In Progress | 20% |
| Phase 3: Chatbot Page | ⏳ Pending | 0% |
| Phase 4: Weather Page | ⏳ Pending | 0% |

---

## 🎯 Next Steps

### Immediate (Phase 2):
1. Update guide.html with Tailwind layout
2. Update contact.html with Tailwind layout
3. Update sticktree.html with Tailwind layout
4. Update blognews.html with Tailwind layout
5. Test all pages on mobile and desktop

### After Phase 2 (Phase 3):
1. Design chatbot interface
2. Create chatbot.html template
3. Add chatbot route and API
4. Test conversation flow
5. Add chatbot to navigation

### After Phase 3 (Phase 4):
1. Sign up for OpenWeatherMap API
2. Add weather API key to .env
3. Create weather.html template
4. Add weather route and API
5. Test weather lookups
6. Add farming recommendations
7. Add weather to navigation

---

## 📝 Navigation Structure (After All Phases)

```
Desktop Navigation:
🏠 Home (/)
📖 Hướng dẫn (/guide)
📞 Liên hệ (/contact)
🌳 Khám phá (/sticktree)
📰 Tin tức (/blognews)
🤖 Chatbot (/chatbot)         [NEW]
🌤️ Thời tiết (/weather)       [NEW]

Mobile Menu: Same with hamburger icon
```

---

## 🔍 Testing Checklist

### Docker Test:
- [ ] Build image with .env file
- [ ] Run container
- [ ] Check logs for API key confirmation
- [ ] Upload image and test diagnosis
- [ ] Test chatbot (should work now!)

### Template Sync Test:
- [ ] All pages have same navbar
- [ ] All pages have same footer
- [ ] All pages have mobile menu
- [ ] All pages responsive
- [ ] All colors consistent
- [ ] All animations work

### Chatbot Page Test:
- [ ] Page loads correctly
- [ ] Chat interface displays
- [ ] Can send messages
- [ ] AI responses work
- [ ] Quick suggestions work
- [ ] Auto-scroll works
- [ ] Mobile responsive

### Weather Page Test:
- [ ] Page loads correctly
- [ ] Search form works
- [ ] Weather data displays
- [ ] Forecast shows correctly
- [ ] Farming advice appears
- [ ] Mobile responsive

---

**Status**: Ready to proceed with Phase 2
**Current Task**: Update guide.html with modern Tailwind layout
**ETA**: All 4 phases ~2-3 hours total
