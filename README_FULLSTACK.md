# 🌱 Nông Trí AI - Fullstack Architecture

**Version 2.0.0** - Modern Fullstack Application with separated Frontend and Backend

---

## 📁 Project Structure

```
plant_disease_diagnosis_app/
├── backend/                    # Backend REST API (FastAPI)
│   ├── app/
│   │   ├── main.py            # Main FastAPI application
│   │   ├── core/
│   │   │   └── config.py      # Configuration & settings
│   │   ├── api/               # API routers
│   │   │   ├── diagnosis.py   # Disease diagnosis endpoints
│   │   │   ├── chatbot.py     # AI chatbot endpoints
│   │   │   └── weather.py     # Weather forecast endpoints
│   │   ├── ml_models/         # ML models (ONNX)
│   │   ├── utils/             # Utility functions
│   │   └── mapping/           # Disease mappings
│   ├── requirements.txt       # Python dependencies
│   ├── .env                   # Environment variables
│   └── Dockerfile             # Backend Docker image
│
├── frontend/                   # Frontend Static Site
│   ├── public/
│   │   ├── index.html         # Main page
│   │   ├── pages/             # Other HTML pages
│   │   ├── assets/            # Static assets
│   │   │   ├── css/          # Stylesheets
│   │   │   ├── js/           # JavaScript files
│   │   │   └── img/          # Images
│   │   └── config.js          # Frontend configuration
│   ├── nginx.conf             # Nginx configuration
│   └── Dockerfile             # Frontend Docker image
│
├── docker-compose.yml          # Docker Compose orchestration
└── README_FULLSTACK.md         # This file
```

---

## 🚀 Quick Start

### Option 1: Docker Compose (Recommended)

```bash
# 1. Navigate to project directory
cd plant_disease_diagnosis_app

# 2. Start all services
docker-compose up -d

# 3. Access the application
Frontend: http://localhost:3000
Backend API: http://localhost:8000
API Docs: http://localhost:8000/docs
```

### Option 2: Manual Setup (Development)

#### Backend Setup:

```bash
# 1. Navigate to backend directory
cd backend

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
# Edit .env and add your API keys

# 5. Run backend server
cd app
python main.py

# Backend will run on http://localhost:8000
```

#### Frontend Setup:

```bash
# 1. Navigate to frontend directory
cd frontend

# 2. Serve with any HTTP server
# Option A: Python HTTP Server
python3 -m http.server 3000 --directory public

# Option B: Node.js HTTP Server
npx http-server public -p 3000

# Option C: PHP Built-in Server
php -S localhost:3000 -t public

# Frontend will run on http://localhost:3000
```

---

## 🔧 Configuration

### Backend Configuration

Edit `backend/.env`:

```env
# Google Gemini AI API
GEMINI_API_KEY=your-gemini-api-key-here

# OpenWeatherMap API
OPENWEATHER_API_KEY=your-openweather-api-key-here

# Model Path
MODEL_PATH=app/ml_models/cnn_model.onnx

# Server Settings
DEBUG=False
```

### Frontend Configuration

Edit `frontend/public/config.js`:

```javascript
const config = {
    API_URL: 'http://localhost:8000',  // Backend URL
    // ... other settings
};
```

---

## 📡 API Endpoints

### Base URL: `http://localhost:8000`

#### Health Check
```http
GET /health
```

#### Diagnosis API
```http
POST /api/v1/diagnose
Content-Type: multipart/form-data

{
  "file": [image file]
}
```

#### Chatbot API
```http
POST /api/v1/chat
Content-Type: application/json

{
  "question": "Cách phòng bệnh đạo ôn lúa?"
}
```

#### Weather API
```http
POST /api/v1/forecast
Content-Type: application/json

{
  "location": "Ha Noi"
}
```

#### Get Diseases List
```http
GET /api/v1/diseases
```

#### Get Popular Cities
```http
GET /api/v1/cities
```

---

## 🏗️ Architecture

### Backend (FastAPI)
- **Framework**: FastAPI 
- **AI/ML**: Google Gemini AI, ONNX Runtime
- **APIs**: OpenWeatherMap
- **Port**: 8000
- **Features**:
  - RESTful API design
  - Automatic API documentation (Swagger/OpenAPI)
  - CORS enabled
  - Async request handling
  - Model inference optimization

### Frontend (Static Site)
- **Server**: Nginx
- **Framework**: Vanilla JavaScript + Alpine.js
- **Styling**: Tailwind CSS
- **Port**: 3000
- **Features**:
  - Modern responsive design
  - SPA-like navigation
  - API integration
  - Image upload and preview
  - Real-time chat interface

### Communication Flow
```
User → Frontend (Port 3000) → Backend API (Port 8000) → ML Model / External APIs
                                                      ↓
User ← Frontend ← JSON Response ←────────────────────┘
```

---

## 🐳 Docker Commands

### Build and Run

```bash
# Build all services
docker-compose build

# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# View specific service logs
docker-compose logs -f backend
docker-compose logs -f frontend

# Stop all services
docker-compose down

# Rebuild and restart
docker-compose up -d --build
```

### Individual Service Management

```bash
# Restart backend only
docker-compose restart backend

# Restart frontend only
docker-compose restart frontend

# Check service status
docker-compose ps

# Execute command in backend container
docker-compose exec backend bash

# Execute command in frontend container
docker-compose exec frontend sh
```

---

## 🧪 Testing

### Test Backend API

```bash
# Health check
curl http://localhost:8000/health

# Test chatbot
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "Cách trị bệnh héo rũ?"}'

# Test weather
curl -X POST http://localhost:8000/api/v1/forecast \
  -H "Content-Type: application/json" \
  -d '{"location": "Ha Noi"}'

# Test diagnosis (requires image file)
curl -X POST http://localhost:8000/api/v1/diagnose \
  -F "file=@/path/to/image.jpg"
```

### Test Frontend

1. Open browser: `http://localhost:3000`
2. Test features:
   - Upload image for diagnosis
   - Chat with AI chatbot
   - Check weather forecast
   - Navigate between pages

---

## 📊 Monitoring & Debugging

### Backend Logs

```bash
# View backend logs
docker-compose logs -f backend

# Check for errors
docker-compose logs backend | grep -i error

# Monitor requests
docker-compose logs backend | grep -i "POST\|GET"
```

### Frontend Logs

```bash
# View frontend logs
docker-compose logs -f frontend

# Check Nginx access logs
docker-compose exec frontend cat /var/log/nginx/access.log

# Check Nginx error logs
docker-compose exec frontend cat /var/log/nginx/error.log
```

### API Documentation

Access interactive API docs:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## 🔐 Security Considerations

### Production Deployment

1. **Environment Variables**:
   - Never commit `.env` files
   - Use secrets management (Docker Secrets, Kubernetes Secrets)
   - Rotate API keys regularly

2. **CORS Configuration**:
   ```python
   # backend/app/core/config.py
   ALLOWED_ORIGINS = [
       "https://yourdomain.com",  # Production frontend URL
   ]
   ```

3. **HTTPS**:
   - Use SSL/TLS certificates
   - Configure reverse proxy (Nginx, Traefik)
   - Enable HSTS headers

4. **Rate Limiting**:
   - Implement API rate limiting
   - Use tools like `slowapi` or `fastapi-limiter`

5. **Input Validation**:
   - Validate all user inputs
   - Sanitize file uploads
   - Limit file sizes

---

## 🚀 Deployment

### Deploy to Production

#### Option 1: Docker Compose on VPS

```bash
# 1. Copy project to server
scp -r plant_disease_diagnosis_app user@server:/path/to/app

# 2. SSH into server
ssh user@server

# 3. Navigate to project
cd /path/to/app

# 4. Configure environment
nano backend/.env

# 5. Start services
docker-compose -f docker-compose.prod.yml up -d
```

#### Option 2: Kubernetes

```bash
# 1. Build and push images
docker build -t your-registry/nongtri-backend:v2 backend/
docker build -t your-registry/nongtri-frontend:v2 frontend/
docker push your-registry/nongtri-backend:v2
docker push your-registry/nongtri-frontend:v2

# 2. Apply Kubernetes manifests
kubectl apply -f k8s/

# 3. Check deployment
kubectl get pods
kubectl get services
```

#### Option 3: Cloud Platforms

- **AWS**: Elastic Beanstalk, ECS, or EKS
- **Google Cloud**: Cloud Run, GKE
- **Azure**: App Service, AKS
- **Heroku**: Deploy with Heroku CLI

---

## 🔄 Migration from Monolithic

If migrating from old monolithic structure:

```bash
# 1. Backup old structure
cp -r plant_disease_diagnosis_app plant_disease_diagnosis_app_backup

# 2. The fullstack structure is already created in:
#    - backend/ (API only)
#    - frontend/ (Static files only)

# 3. Old files remain in root:
#    - main.py (monolithic)
#    - templates/ (old HTML)
#    - static/ (old assets)

# 4. You can now run:
#    - Old monolithic: python3 main.py (port 8000)
#    - New fullstack: docker-compose up (frontend:3000, backend:8000)

# 5. Test both and switch when ready
```

---

## 📝 Development Workflow

### Backend Development

```bash
# 1. Make changes in backend/app/
# 2. Test locally
cd backend/app
python main.py

# 3. Test with docker
docker-compose up --build backend

# 4. Check API docs
open http://localhost:8000/docs
```

### Frontend Development

```bash
# 1. Make changes in frontend/public/
# 2. Test locally (auto-reload)
cd frontend/public
python3 -m http.server 3000

# 3. Test with docker
docker-compose up --build frontend

# 4. Open browser
open http://localhost:3000
```

---

## 🐛 Troubleshooting

### Backend Issues

**Problem**: Module not found
```bash
# Solution: Reinstall dependencies
cd backend
pip install -r requirements.txt
```

**Problem**: Model not loading
```bash
# Solution: Check model path
ls backend/app/ml_models/cnn_model.onnx
```

**Problem**: API key errors
```bash
# Solution: Verify .env file
cat backend/.env
```

### Frontend Issues

**Problem**: Can't connect to backend
```bash
# Solution: Check backend is running
curl http://localhost:8000/health

# Update frontend/public/config.js with correct API_URL
```

**Problem**: Static files not loading
```bash
# Solution: Check file paths in HTML
# Ensure assets are in frontend/public/assets/
```

### Docker Issues

**Problem**: Port already in use
```bash
# Solution: Change ports in docker-compose.yml
ports:
  - "8001:8000"  # Change 8000 to 8001
```

**Problem**: Build fails
```bash
# Solution: Clean and rebuild
docker-compose down
docker system prune -a
docker-compose build --no-cache
```

---

## 🎯 Next Steps

1. **Add Authentication**:
   - Implement JWT tokens
   - User registration/login
   - Protected routes

2. **Database Integration**:
   - Add PostgreSQL/MongoDB
   - Store user data
   - Save diagnosis history

3. **Caching**:
   - Redis for API responses
   - Cache weather data
   - Cache AI responses

4. **Monitoring**:
   - Prometheus + Grafana
   - Application metrics
   - Error tracking (Sentry)

5. **CI/CD**:
   - GitHub Actions
   - Automated testing
   - Auto-deployment

---

## 📞 Support

For issues or questions:
- Email: support@nongtri.vn
- GitHub: [Create an issue]
- Documentation: `/docs`

---

## 📄 License

© 2025 Nông Trí AI - All Rights Reserved

---

**Version**: 2.0.0  
**Last Updated**: November 11, 2025  
**Architecture**: Fullstack (Frontend + Backend)
