# 🌱 Nông Trí AI - Plant Disease Diagnosis System

An intelligent web application for diagnosing plant diseases using AI, featuring ONNX machine learning models and Gemini AI chatbot for treatment recommendations.

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.9+-green.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-teal.svg)
![License](https://img.shields.io/badge/license-Proprietary-red.svg)

---

## ✨ Features

### 🔬 Disease Detection
- **AI-Powered Diagnosis**: Upload plant images for instant disease detection
- **High Accuracy**: ONNX-optimized CNN model
- **14 Plant Types Supported**: Rice, tomato, apple, potato, and more
- **Confidence Scoring**: Get reliability percentage for each diagnosis

### 💬 AI Treatment Assistant
- **Gemini AI Integration**: Powered by Google's Gemini 1.5 Flash
- **Personalized Treatment Plans**: Step-by-step instructions
- **Cost Estimates**: Treatment costs in Vietnamese Dong (VND)
- **Interactive Chat**: Ask follow-up questions about treatment
- **Quick Replies**: One-click access to common questions

### 🎨 Modern UI/UX
- **Drag & Drop Upload**: Easy image upload interface
- **Live Preview**: See images before uploading
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Vietnamese Language**: Full Vietnamese language support
- **Real-time Updates**: HTMX-powered smooth interactions

---

## 📸 Screenshots

### Homepage
Modern drag & drop interface with live preview

### Diagnosis Results
Color-coded confidence bars and visual probability display

### AI Chatbot
Interactive treatment recommendations with Q&A

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9 or higher
- pip package manager
- Gemini API key ([Get it here](https://aistudio.google.com/app/apikey))

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd plant_disease_diagnosis_app
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure environment**
```bash
# Create .env file
cp .env.example .env

# Edit .env and add your Gemini API key
GEMINI_API_KEY=your-actual-api-key-here
```

4. **Add ONNX model**
Place your trained model at:
```
models/cnn_model.onnx
```

5. **Run the application**
```bash
python main.py
```

6. **Access the application**
Open your browser and navigate to:
```
http://localhost:8000
```

---

## 🐳 Docker Deployment

### Build and Run
```bash
# Build image
docker build -t nong-tri-ai .

# Run container
docker run -d -p 8000:8000 \
  -e GEMINI_API_KEY=your-key-here \
  --name plant-diagnosis \
  nong-tri-ai
```

### Docker Compose
```yaml
version: '3.8'
services:
  app:
    build: .
    ports:
      - "8000:8000"
    environment:
      - GEMINI_API_KEY=${GEMINI_API_KEY}
    volumes:
      - ./models:/app/models
    restart: unless-stopped
```

---

## 📁 Project Structure

```
plant_disease_diagnosis_app/
├── main.py                     # FastAPI application
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Docker configuration
├── .env                        # Environment variables (not committed)
├── .gitignore                  # Git ignore rules
│
├── templates/                  # HTML templates (Jinja2)
│   ├── index.html             # Homepage with upload form
│   ├── result.html            # Diagnosis results + chatbot
│   ├── guide.html             # User guide
│   ├── contact.html           # Contact page
│   ├── sticktree.html         # Plant discovery
│   └── blognews.html          # Agricultural news
│
├── static/                     # Static assets
│   ├── img/                   # Images
│   └── style.css              # (Legacy - using TailwindCSS)
│
├── utils/                      # Utility functions
│   └── inference_utils.py     # Image preprocessing & inference
│
├── mapping/                    # Disease mappings
│   ├── mapping.json           # Disease name mappings
│   └── index_mapping.json     # Index to label mappings
│
├── models/                     # ML models
│   └── cnn_model.onnx         # Trained ONNX model
│
├── docs/                       # Documentation
│   ├── API_DOCUMENTATION.md   # Complete API reference
│   └── archive/               # Phase documentation
│
└── README.md                   # This file
```

---

## 🌾 Supported Plants & Diseases

| Plant | Diseases Supported |
|-------|-------------------|
| **Rice** (Lúa) | Leaf Blast, Brown Spot, Sheath Blight, Bacterial Leaf Blight, Leaf Scald, Healthy |
| **Tomato** (Cà chua) | Late Blight, Early Blight, Septoria Leaf Spot, Target Spot, Tomato Mosaic Virus, Bacterial Spot, Healthy |
| **Apple** (Táo) | Cedar Apple Rust, Apple Scab, Black Rot, Healthy |
| **Potato** (Khoai tây) | Early Blight, Late Blight, Healthy |
| **Strawberry** (Dâu tây) | Leaf Scorch, Healthy |
| **Durian** (Sầu riêng) | Leaf Blight, Healthy Leaf, Allocaridara Attack, Algal Leaf Spot |
| **Corn** (Ngô) | Common Rust, Northern Leaf Blight, Cercospora Leaf Spot, Healthy |
| **Banana** (Chuối) | Fruit-Scarring Beetle, Anthracnose, Black/Yellow Sigatoka, Healthy |
| **Grape** (Nho) | Black Rot, Leaf Blight, Esca, Healthy |
| **Pepper** (Ớt) | Bacterial Spot, Healthy |
| **Mango** (Xoài) | Bacterial Canker, Anthracnose, Powdery Mildew, Sooty Mould, Healthy |
| **Orange** (Cam) | Citrus Canker, Nutrient Deficiency, Greening, Healthy |
| **Peach** (Đào) | Bacterial Spot, Healthy |

---

## 🔌 API Endpoints

### Web Routes
- `GET /` - Homepage
- `GET /guide` - User guide
- `GET /contact` - Contact page
- `GET /sticktree` - Plant discovery
- `GET /blognews` - Agricultural news

### API Endpoints
- `POST /predict/` - Disease diagnosis
- `GET /api/v1/treatment` - Get treatment plan
- `POST /api/v1/chat` - Chat with AI assistant
- `GET /test-ai` - Test API connection

📖 **Full API Documentation**: See [API_DOCUMENTATION.md](docs/API_DOCUMENTATION.md)

---

## 🛠️ Technologies Used

### Backend
- **FastAPI** - Modern Python web framework
- **ONNX Runtime** - Optimized model inference
- **Gemini AI** - Google's generative AI (1.5 Flash)
- **Python 3.9+** - Core language

### Frontend
- **Jinja2** - Template engine
- **TailwindCSS** - Utility-first CSS framework
- **HTMX** - HTML over the wire interactions
- **Alpine.js** - Lightweight JavaScript framework

### Machine Learning
- **PyTorch/TorchVision** - Image preprocessing
- **ONNX** - Cross-platform model format
- **PIL/Pillow** - Image manipulation

---

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Required: Gemini AI API Key
GEMINI_API_KEY=your-gemini-api-key-here

# Optional: Model path (defaults to models/cnn_model.onnx)
MODEL_PATH=models/cnn_model.onnx

# Optional: Logging level
LOG_LEVEL=INFO
```

### Model Requirements

The ONNX model should:
- Accept input shape: `(1, 3, 256, 256)` - RGB images
- Output: Classification probabilities for all disease classes
- Be trained on classes matching `mapping/mapping.json`

---

## 🧪 Testing

### Manual Testing
```bash
# Start the application
python main.py

# In another terminal, test the API
curl -X POST http://localhost:8000/predict/ \
  -F "fruit=tomato" \
  -F "file=@test_image.jpg"
```

### Browser Testing
1. Open http://localhost:8000
2. Upload a test image
3. Select plant type
4. Click "Chẩn đoán ngay"
5. Review diagnosis results
6. Click "Tư vấn điều trị" to test chatbot
7. Try quick reply buttons
8. Ask custom questions

---

## 💰 Cost & Performance

### API Costs (Gemini AI Free Tier)
- **gemini-1.5-flash**: 15 requests/minute (free)
- **Typical conversation**: ~$0.002 per session
- **1000 users/month**: ~$2-5/month

### Performance
- **Image Upload**: < 1 second
- **Disease Diagnosis**: 2-3 seconds
- **Treatment Generation**: 2-5 seconds
- **Chat Response**: 1-3 seconds

---

## 🔒 Security Considerations

### Current Implementation
- Environment variables for API keys
- .gitignore protects sensitive files
- Input validation on file uploads
- Error handling prevents information leakage

### Production Recommendations
1. **Add HTTPS/SSL** - Encrypt all traffic
2. **Implement Authentication** - API key or JWT tokens
3. **Rate Limiting** - Prevent abuse
4. **Input Sanitization** - Protect against injections
5. **CORS Configuration** - Restrict allowed origins
6. **Content Security Policy** - XSS protection
7. **Request Logging** - Monitor suspicious activity
8. **Error Tracking** - Sentry or similar service

---

## 🐛 Troubleshooting

### Common Issues

**1. Model not loading**
```
Error: "Model is loading, please try again shortly."
Solution: 
- Check models/cnn_model.onnx exists
- Verify file is valid ONNX format
- Wait a few seconds for model initialization
```

**2. Gemini AI not responding**
```
Error: "GEMINI_API_KEY not configured"
Solution:
- Add GEMINI_API_KEY to .env file
- Verify API key is valid
- Check internet connection
- Verify API quota not exceeded
```

**3. Upload fails**
```
Error: "File phải là ảnh (JPEG/PNG/...)"
Solution:
- Use JPEG or PNG format only
- Check file is not corrupted
- Ensure file size < 10MB
```

**4. Incorrect diagnosis**
```
Low confidence or wrong result
Solution:
- Take clearer photo of affected area
- Ensure good lighting
- Focus on diseased part
- Try different angle
```

**5. Slow responses**
```
Long loading times
Solution:
- First request is slower (cold start)
- Check internet speed
- Consider upgrading to Pro model
- Optimize image size before upload
```

---

## 📊 Monitoring & Logging

### Application Logs
Logs are written to console (stdout) by default.

To save logs to file:
```bash
python main.py > app.log 2>&1
```

### Log Levels
- `INFO` - Normal operations
- `WARNING` - Non-critical issues
- `ERROR` - Errors requiring attention

---

## 🔄 Updates & Maintenance

### Regular Maintenance Tasks
1. **Monitor API Usage** - Track Gemini API quota
2. **Update Dependencies** - `pip list --outdated`
3. **Review Logs** - Check for errors
4. **Test Core Features** - Diagnosis & chatbot
5. **Backup Database** - If implemented
6. **Update Treatment Database** - Add new diseases

### Updating Dependencies
```bash
# Update all packages
pip install --upgrade -r requirements.txt

# Update specific package
pip install --upgrade fastapi
```

---

## 🤝 Contributing

This is a proprietary project. For internal contributors:

1. Create feature branch: `git checkout -b feature/your-feature`
2. Make changes and test thoroughly
3. Commit with clear messages
4. Submit pull request for review
5. Wait for approval before merging

---

## 📜 License

**Proprietary License** - © 2025 Nông Trí AgriTech

All rights reserved. This software and associated documentation files are proprietary and confidential.

---

## 📞 Contact & Support

- **Email**: support@nongtri.vn
- **Website**: [Coming Soon]
- **Issue Tracker**: Internal only

---

## 🙏 Acknowledgments

- **FastAPI** - Web framework
- **Google Gemini AI** - AI chatbot
- **TailwindCSS** - UI styling
- **HTMX** - Dynamic interactions
- **ONNX Runtime** - Model inference

---

## 📚 Additional Documentation

- [API Documentation](docs/API_DOCUMENTATION.md) - Complete API reference
- [Phase Documentation](docs/archive/) - Development phase details
- [Deployment Guide](Dockerfile) - Docker deployment

---

**Version**: 1.0.0  
**Last Updated**: November 11, 2025  
**Status**: Production Ready ✅

---

Made with ❤️ for Vietnamese farmers 🌾
