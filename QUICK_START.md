# Quick Start Guide - Nông Trí AI

## 🚀 Getting Started

### Start the Application
```bash
cd /Users/nguyenvandunghaha/Desktop/KLTN/plant_disease_diagnosis_app
docker-compose up -d
```

### Access the Application
- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs

### Test Account
- **Email:** user@test.com
- **Password:** pass123

---

## 📱 Main Features

### 1. Home Page (/)
- Overview of all features
- Quick links to main sections
- Beautiful gradient design

### 2. Chatbot (/chatbot) ✨ NEW!
**For Guests:**
- Chat with AI assistant
- Get farming advice
- Messages not saved

**For Logged-in Users:**
- All guest features PLUS:
- 💾 Conversation history saved
- 📝 Multiple conversations
- 🔄 Switch between conversations
- 🗑️ Delete old conversations
- 📊 View conversation metadata

### 3. Disease Diagnosis (/diagnose)
- Upload plant image
- AI identifies disease
- Get treatment recommendations

### 4. Weather Forecast (/weather)
- Enter location
- View 5-day forecast
- Farming recommendations

### 5. User Authentication
- Register new account (/register)
- Login (/login)
- User profile management
- Secure JWT authentication

---

## 🎯 Quick Testing Scenarios

### Test 1: Guest Chatbot (30 seconds)
1. Go to http://localhost:3000/chatbot
2. Type: "Cách trồng lúa?"
3. Send and wait for response
4. Refresh page → messages gone ✓

### Test 2: Authenticated Chat History (2 minutes)
1. Click "Đăng nhập" → Login with test account
2. Go to /chatbot
3. Notice sidebar appears
4. Send message: "Triệu chứng bệnh đạo ôn?"
5. Wait for response
6. Notice conversation appears in sidebar
7. Refresh page → messages still there ✓
8. Click "New Conversation"
9. Send another message
10. Click between conversations → both work ✓

### Test 3: Delete Conversation (30 seconds)
1. While logged in at /chatbot
2. Hover over a conversation
3. Click red delete button
4. Confirm deletion
5. Conversation removed ✓

---

## 🛠️ Development Commands

### View Logs
```bash
# All logs
docker-compose logs -f

# Frontend only
docker-compose logs -f frontend

# Backend only
docker-compose logs -f backend
```

### Restart Services
```bash
# Restart all
docker-compose restart

# Restart frontend only
docker-compose restart frontend

# Restart backend only
docker-compose restart backend
```

### Rebuild After Code Changes
```bash
# Rebuild and restart
docker-compose up -d --build

# Rebuild specific service
docker-compose up -d --build frontend
```

### Stop Application
```bash
docker-compose down
```

### Access Database
```bash
# Enter backend container
docker exec -it nongtri_backend bash

# Open SQLite
sqlite3 /app/data/nongtri.db

# View tables
.tables

# View conversations
SELECT * FROM conversations;

# View messages
SELECT * FROM chat_history;

# Exit
.exit
```

---

## 📂 Project Structure

```
plant_disease_diagnosis_app/
├── backend/
│   ├── app/
│   │   ├── api/          # API endpoints
│   │   │   ├── auth.py        # Authentication
│   │   │   ├── chatbot.py     # Chat with history
│   │   │   ├── conversations.py  # Conversation management
│   │   │   ├── diagnosis.py  # Disease detection
│   │   │   └── forecast.py   # Weather forecast
│   │   ├── core/         # Core utilities
│   │   │   ├── auth.py        # Auth middleware
│   │   │   ├── security.py    # JWT & hashing
│   │   │   └── database_init.py
│   │   ├── models/       # Database models
│   │   │   ├── user.py
│   │   │   ├── conversation.py
│   │   │   └── chat_history.py
│   │   ├── schemas/      # Pydantic schemas
│   │   │   ├── auth.py
│   │   │   └── chat.py
│   │   ├── database.py   # DB config
│   │   └── main.py       # FastAPI app
│   ├── data/             # SQLite database
│   │   └── nongtri.db
│   └── requirements.txt
│
├── frontend/
│   ├── public/
│   │   ├── pages/        # HTML pages
│   │   │   ├── chatbot.html   # Chat with sidebar
│   │   │   ├── login.html
│   │   │   ├── register.html
│   │   │   └── ...
│   │   ├── js/          # JavaScript
│   │   │   ├── auth.js        # Authentication utils
│   │   │   └── chat-history.js # Conversation management
│   │   └── index.html   # Home page
│   └── nginx.conf
│
├── docker-compose.yml    # Docker orchestration
├── CHANGES.md           # Full development log
├── PHASE5_COMPLETE.md   # Phase 5 summary
├── PHASE5_TESTING_GUIDE.md # Testing guide
└── QUICK_START.md       # This file
```

---

## 🔧 API Endpoints

### Authentication
```
POST   /api/v1/auth/register    # Register new user
POST   /api/v1/auth/login       # Login
GET    /api/v1/auth/me          # Get current user
POST   /api/v1/auth/logout      # Logout
```

### Conversations (Requires Auth)
```
POST   /api/v1/conversations      # Create conversation
GET    /api/v1/conversations      # List conversations
GET    /api/v1/conversations/{id} # Get conversation detail
PUT    /api/v1/conversations/{id} # Update conversation
DELETE /api/v1/conversations/{id} # Delete conversation
```

### Chatbot
```
POST   /api/v1/chat             # Send message (auto-saves if authenticated)
```

### Other Features
```
POST   /api/v1/diagnose         # Upload image for diagnosis
POST   /api/v1/forecast         # Get weather forecast
```

---

## 🎨 Technology Stack

### Frontend
- **HTML/CSS** - Structure and styling
- **Tailwind CSS** - Utility-first CSS framework
- **Alpine.js** - Reactive JavaScript framework
- **Nginx** - Web server

### Backend
- **Python 3.11** - Programming language
- **FastAPI** - Web framework
- **SQLAlchemy** - ORM for database
- **SQLite** - Database
- **JWT** - Authentication tokens
- **Bcrypt** - Password hashing
- **Gemini AI** - Chatbot intelligence
- **ONNX Runtime** - Disease detection model

### DevOps
- **Docker** - Containerization
- **Docker Compose** - Multi-container orchestration

---

## 🐛 Troubleshooting

### Issue: Container won't start
```bash
# Check logs
docker-compose logs

# Remove and rebuild
docker-compose down
docker-compose up -d --build
```

### Issue: Port already in use
```bash
# Find process using port 3000
lsof -i :3000

# Kill process
kill -9 <PID>

# Or change port in docker-compose.yml
```

### Issue: Database locked
```bash
# Stop all containers
docker-compose down

# Remove database (will lose data!)
rm backend/data/nongtri.db

# Restart
docker-compose up -d
```

### Issue: Frontend not showing changes
```bash
# Hard refresh browser (Cmd+Shift+R on Mac, Ctrl+Shift+R on Windows)
# Or clear browser cache

# Rebuild container
docker-compose up -d --build frontend
```

### Issue: Can't login
```bash
# Check if backend is running
curl http://localhost:8000/docs

# Check test user exists
docker exec -it nongtri_backend bash
sqlite3 /app/data/nongtri.db
SELECT * FROM users WHERE email='user@test.com';
```

---

## 📖 Documentation

- **CHANGES.md** - Complete development history (Phases 1-5)
- **PHASE5_COMPLETE.md** - Chat history frontend details
- **PHASE5_TESTING_GUIDE.md** - Comprehensive testing guide
- **README.md** - Project overview
- **MIGRATION_GUIDE.md** - Architecture evolution

---

## ✅ Current Status

### Completed Features (Phases 1-5):
- ✅ Database setup with SQLAlchemy
- ✅ User authentication (register, login, JWT)
- ✅ Login/register pages with beautiful UI
- ✅ Navigation with user menu
- ✅ Chat history backend (auto-save messages)
- ✅ Conversation management (create, read, delete)
- ✅ Chat history frontend (sidebar with conversation list)
- ✅ Guest user support (chat without saving)
- ✅ Responsive design for mobile/desktop

### Next Phase (Phase 6):
- Integration testing
- User acceptance testing
- Performance optimization
- Production deployment

---

## 🎓 For Developers

### Add New API Endpoint
1. Create route in `backend/app/api/`
2. Import in `backend/app/main.py`
3. Register router: `app.include_router(new_router)`

### Add New Page
1. Create HTML in `frontend/public/pages/`
2. Add link in navigation
3. Rebuild frontend container

### Modify Database Schema
1. Update model in `backend/app/models/`
2. Delete database: `rm backend/data/nongtri.db`
3. Restart backend (auto-creates tables)

---

## 📞 Support

**Issues?** Check the troubleshooting section above.

**Questions?** Review the documentation files:
- CHANGES.md for development history
- PHASE5_COMPLETE.md for chat history details
- PHASE5_TESTING_GUIDE.md for testing procedures

---

**Last Updated:** 2025-11-11
**Version:** 1.0 (Phase 5 Complete)
