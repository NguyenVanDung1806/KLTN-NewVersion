# 🌱 Nông Trí AI - Plant Disease Diagnosis System

**Modern Fullstack Application** for plant disease diagnosis using AI and ML

![Version](https://img.shields.io/badge/version-2.0.0-green)
![Architecture](https://img.shields.io/badge/architecture-fullstack-blue)
![License](https://img.shields.io/badge/license-proprietary-red)

---

## 🚀 Quick Start

```bash
# Clone the repository
git clone <your-repo-url>
cd plant_disease_diagnosis_app

# Start with Docker Compose (Recommended)
docker-compose up -d

# Access the application
Frontend: http://localhost:3000
Backend API: http://localhost:8000
API Documentation: http://localhost:8000/docs
```

---

## 📖 Features

- 🔬 **Disease Diagnosis**: Upload plant images for AI-powered disease detection
- 🤖 **AI Chatbot**: Get agricultural advice from Gemini AI
- 🌤️ **Weather Forecast**: Check weather with farming recommendations
- 📚 **Disease Encyclopedia**: Browse 10+ common plant diseases
- 📱 **Responsive Design**: Works on desktop, tablet, and mobile
- 🐳 **Docker Ready**: Easy deployment with Docker Compose

---

## 🏗️ Architecture

```
┌─────────────────┐
│   Frontend      │  Port 3000 (Nginx)
│   Static HTML   │  • Tailwind CSS
│   + Alpine.js   │  • Responsive Design
└────────┬────────┘
         │ API Calls
         ▼
┌─────────────────┐
│   Backend API   │  Port 8000 (FastAPI)
│   REST API      │  • ONNX ML Model
│                 │  • Gemini AI
│                 │  • OpenWeather API
└─────────────────┘
```

---

## 📁 Project Structure

```
plant_disease_diagnosis_app/
├── backend/              # Backend REST API (FastAPI)
│   ├── app/
│   │   ├── main.py
│   │   ├── api/         # API routes
│   │   ├── core/        # Configuration
│   │   └── ml_models/   # ML models
│   └── Dockerfile
│
├── frontend/             # Frontend (Nginx + Static Files)
│   ├── public/
│   │   ├── index.html
│   │   ├── pages/
│   │   └── assets/
│   └── Dockerfile
│
├── archive/              # Old monolithic version (backup)
├── docker-compose.yml    # Multi-container orchestration
├── README.md            # This file
└── README_FULLSTACK.md  # Detailed documentation
```

---

## 🛠️ Installation

### Prerequisites

- Docker & Docker Compose (recommended)
- OR: Python 3.11+, Nginx/HTTP server

### Method 1: Docker Compose (Recommended)

```bash
# 1. Start services
docker-compose up -d

# 2. Check status
docker-compose ps

# 3. View logs
docker-compose logs -f

# 4. Stop services
docker-compose down
```

### Method 2: Manual Setup

**Backend:**
```bash
cd backend
pip install -r requirements.txt
cd app
python main.py
```

**Frontend:**
```bash
cd frontend/public
python -m http.server 3000
```

---

## 🔑 Configuration

Create/edit `backend/.env`:

```env
# Google Gemini AI
GEMINI_API_KEY=your-key-here

# OpenWeatherMap API
OPENWEATHER_API_KEY=your-key-here

# Model Path
MODEL_PATH=app/ml_models/cnn_model.onnx
```

---

## 📡 API Endpoints

**Base URL:** `http://localhost:8000`

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Health check |
| `/api/v1/diagnose` | POST | Diagnose disease from image |
| `/api/v1/chat` | POST | Chat with AI assistant |
| `/api/v1/forecast` | POST | Get weather forecast |
| `/api/v1/diseases` | GET | List all diseases |
| `/docs` | GET | Interactive API documentation |

---

## 🧪 Testing

```bash
# Test backend health
curl http://localhost:8000/health

# Test chatbot
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{"question":"Cách phòng bệnh đạo ôn lúa?"}'

# Test weather
curl -X POST http://localhost:8000/api/v1/forecast \
  -H "Content-Type: application/json" \
  -d '{"location":"Ha Noi"}'

# Test frontend
open http://localhost:3000
```

---

## 📚 Documentation

- **[README_FULLSTACK.md](README_FULLSTACK.md)** - Complete fullstack guide
- **[MIGRATION_GUIDE.md](MIGRATION_GUIDE.md)** - Migration from monolithic
- **[FIXES_COMPLETE.md](FIXES_COMPLETE.md)** - Bug fixes documentation
- **API Docs** - http://localhost:8000/docs (when running)

---

## 🔐 Security

- ✅ CORS configuration for cross-origin requests
- ✅ Environment variables for sensitive data
- ✅ Input validation on all endpoints
- ✅ File size limits on uploads
- ⚠️ **Remember**: Never commit `.env` files with real API keys

---

## 🚀 Deployment

### Production Deployment

1. **Update Configuration:**
   ```bash
   # backend/.env
   GEMINI_API_KEY=your-production-key
   OPENWEATHER_API_KEY=your-production-key
   ```

2. **Build and Deploy:**
   ```bash
   docker-compose -f docker-compose.prod.yml up -d
   ```

3. **Configure Domain:**
   - Point domain to server IP
   - Setup SSL/TLS certificates
   - Update CORS settings

---

## 🐛 Troubleshooting

### Backend not starting?
- Check `.env` file exists in `backend/`
- Verify Python dependencies: `pip install -r backend/requirements.txt`
- Check logs: `docker-compose logs backend`

### Frontend can't connect to backend?
- Verify backend is running: `curl http://localhost:8000/health`
- Check `frontend/public/config.js` has correct API URL
- Verify CORS settings in `backend/app/core/config.py`

### Model not loading?
- Check model file exists: `backend/app/ml_models/cnn_model.onnx`
- Verify MODEL_PATH in `.env`

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

---

## 📞 Support

- **Email**: support@nongtri.vn
- **Documentation**: See `README_FULLSTACK.md`
- **Issues**: Create a GitHub issue

---

## 📄 License

© 2025 Nông Trí AI - All Rights Reserved

---

## 🎯 Roadmap

- [ ] User authentication system
- [ ] Database integration (PostgreSQL)
- [ ] Real-time notifications
- [ ] Mobile app (React Native)
- [ ] Multi-language support
- [ ] Advanced analytics dashboard

---

## ✨ Changelog

### Version 2.0.0 (2025-11-11)
- ✅ Converted to fullstack architecture
- ✅ Separated frontend and backend
- ✅ Added Docker Compose support
- ✅ Created REST API
- ✅ Added API documentation
- ✅ Improved UI/UX
- ✅ Added weather forecasting
- ✅ Added AI chatbot

### Version 1.0.0
- Initial monolithic release
- Basic disease diagnosis
- Simple web interface

---

**Made with 💚 for Vietnamese farmers**
