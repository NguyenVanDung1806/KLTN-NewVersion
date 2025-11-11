# Migration Guide: Monolithic → Fullstack

## Overview

This guide helps you migrate from the old monolithic structure to the new fullstack architecture.

---

## What Changed?

### Before (Monolithic):
```
main.py (850 lines)
├── FastAPI app
├── HTML template rendering
├── Static file serving
├── API endpoints
├── Business logic
└── All mixed together
```

### After (Fullstack):
```
backend/ (Pure API)
├── main.py (60 lines)
├── api/diagnosis.py (200 lines)
├── api/chatbot.py (100 lines)
├── api/weather.py (180 lines)
└── Focused, modular

frontend/ (Pure UI)
├── HTML pages
├── JavaScript API calls
├── CSS styling
└── No backend logic
```

---

## Side-by-Side Comparison

| Feature | Monolithic | Fullstack |
|---------|-----------|-----------|
| **Code Organization** | Single file | Modular files |
| **Frontend/Backend** | Mixed | Separated |
| **API Design** | HTML rendering | Pure REST JSON |
| **Scaling** | All-or-nothing | Independent |
| **Deployment** | Single container | Multi-container |
| **Development** | Coupled | Decoupled |
| **Team Work** | Sequential | Parallel |
| **Testing** | Difficult | Easy |

---

## Running Both Versions

### Old Monolithic (Still Works):
```bash
# Port 8000
python3 main.py

# Access at:
http://localhost:8000
```

### New Fullstack:
```bash
# Frontend: Port 3000
# Backend: Port 8000
docker-compose up -d

# Access at:
http://localhost:3000 (Frontend)
http://localhost:8000 (Backend API)
http://localhost:8000/docs (API Docs)
```

**Note**: You can run both simultaneously if you change ports!

---

## API Changes

### Old Monolithic Endpoints:

```http
POST /predict/
Returns: HTML page

POST /api/v1/chat
Form Data: question=...
Returns: HTML snippet

POST /api/v1/weather
Form Data: location=...
Returns: JSON (already REST)
```

### New Fullstack Endpoints:

```http
POST /api/v1/diagnose
Form Data: file=...
Returns: Pure JSON

POST /api/v1/chat
JSON: {"question": "..."}
Returns: Pure JSON

POST /api/v1/forecast
JSON: {"location": "..."}
Returns: Pure JSON
```

**All endpoints now return JSON only!**

---

## Frontend Integration

### Old Way (Server-Side Rendering):
```python
# Backend returns HTML
@app.post("/predict/")
async def predict(file: UploadFile):
    # Process
    return templates.TemplateResponse("result.html", {...})
```

### New Way (Client-Side API Calls):
```javascript
// Frontend calls API
async function diagnoseImage(file) {
    const formData = new FormData();
    formData.append('file', file);
    
    const response = await fetch('http://localhost:8000/api/v1/diagnose', {
        method: 'POST',
        body: formData
    });
    
    const data = await response.json();
    displayResults(data);
}
```

---

## Migration Checklist

### Phase 1: Setup (Already Done ✅)
- [x] Create backend/ directory
- [x] Create frontend/ directory
- [x] Split code into modules
- [x] Create Dockerfiles
- [x] Create docker-compose.yml

### Phase 2: Backend Migration
- [x] Convert to pure REST API
- [x] Remove HTML rendering
- [x] Add CORS support
- [x] Create API routers
- [x] Document endpoints

### Phase 3: Frontend Migration
- [ ] Update HTML to call APIs
- [ ] Add config.js for API URLs
- [ ] Replace form submissions with fetch/axios
- [ ] Handle JSON responses
- [ ] Add error handling

### Phase 4: Testing
- [ ] Test backend APIs
- [ ] Test frontend integration
- [ ] Test end-to-end
- [ ] Performance testing
- [ ] Security testing

### Phase 5: Deployment
- [ ] Configure production URLs
- [ ] Set up SSL/HTTPS
- [ ] Configure CORS properly
- [ ] Deploy backend
- [ ] Deploy frontend
- [ ] Monitor & optimize

---

## File Mapping

### Backend Files:

| Old Location | New Location |
|-------------|-------------|
| `main.py` | `backend/app/main.py` (main app) |
| `main.py` | `backend/app/api/diagnosis.py` (diagnosis logic) |
| `main.py` | `backend/app/api/chatbot.py` (chat logic) |
| `main.py` | `backend/app/api/weather.py` (weather logic) |
| `models/` | `backend/app/ml_models/` |
| `utils/` | `backend/app/utils/` |
| `mapping/` | `backend/app/mapping/` |
| `.env` | `backend/.env` |
| `requirements.txt` | `backend/requirements.txt` |

### Frontend Files:

| Old Location | New Location |
|-------------|-------------|
| `templates/` | `frontend/public/pages/` |
| `static/` | `frontend/public/assets/` |
| N/A | `frontend/public/config.js` (new) |
| N/A | `frontend/nginx.conf` (new) |

---

## Development Workflow

### Old Workflow:
1. Edit `main.py`
2. Restart server
3. Test in browser
4. Repeat

### New Workflow:

**Backend Development**:
1. Edit `backend/app/api/*.py`
2. Server auto-reloads
3. Test API with curl/Postman
4. Check /docs for updates

**Frontend Development**:
1. Edit `frontend/public/*.html`
2. Refresh browser
3. See changes instantly
4. No backend restart needed

**Full Stack Development**:
```bash
# Terminal 1: Backend
cd backend/app
python main.py

# Terminal 2: Frontend
cd frontend/public
python3 -m http.server 3000

# Terminal 3: Testing
curl http://localhost:8000/api/v1/...
```

---

## Common Issues & Solutions

### Issue 1: CORS Errors

**Symptom**:
```
Access to fetch at 'http://localhost:8000/api/v1/...' from origin 
'http://localhost:3000' has been blocked by CORS policy
```

**Solution**:
Update `backend/app/core/config.py`:
```python
ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    # Add your frontend URL
]
```

### Issue 2: API Not Found

**Symptom**:
```
404 Not Found
```

**Solution**:
- Check API URL in `frontend/public/config.js`
- Verify backend is running: `curl http://localhost:8000/health`
- Check endpoint path: `/api/v1/...` (not `/...`)

### Issue 3: Frontend Can't Load

**Symptom**:
```
Failed to load resource
```

**Solution**:
- Check file paths in HTML (use relative paths)
- Ensure assets are in `frontend/public/assets/`
- Check nginx.conf configuration

---

## Best Practices

### Backend:
✅ Use proper HTTP status codes
✅ Validate all inputs
✅ Return consistent JSON structure
✅ Add proper error messages
✅ Log all requests
✅ Use environment variables
✅ Add rate limiting
✅ Implement authentication (if needed)

### Frontend:
✅ Handle loading states
✅ Show error messages
✅ Validate before sending
✅ Use try-catch for API calls
✅ Cache responses when possible
✅ Add retry logic
✅ Show user feedback
✅ Optimize images

---

## Performance Improvements

### Backend:
- Async/await for all I/O
- Connection pooling
- Response caching (Redis)
- Load balancing
- Horizontal scaling

### Frontend:
- CDN for static assets
- Image optimization
- Code minification
- Lazy loading
- Service workers
- HTTP/2

---

## Security Enhancements

### Backend:
```python
# Rate limiting
from slowapi import Limiter
limiter = Limiter(key_func=get_remote_address)

@app.post("/api/v1/chat")
@limiter.limit("10/minute")
async def chat(...):
    ...

# Input validation
from pydantic import BaseModel, validator

class ChatRequest(BaseModel):
    question: str
    
    @validator('question')
    def question_length(cls, v):
        if len(v) > 500:
            raise ValueError('Question too long')
        return v
```

### Frontend:
```javascript
// Sanitize inputs
function sanitize(str) {
    return str.replace(/[<>]/g, '');
}

// HTTPS only
if (location.protocol !== 'https:') {
    location.replace(`https:${location.href.substring(location.protocol.length)}`);
}
```

---

## Deployment Strategies

### Strategy 1: Gradual Migration
1. Deploy fullstack alongside monolithic
2. Redirect 10% traffic to fullstack
3. Monitor and fix issues
4. Gradually increase to 100%
5. Retire monolithic

### Strategy 2: Blue-Green Deployment
1. Keep monolithic running (blue)
2. Deploy fullstack (green)
3. Switch all traffic at once
4. Keep monolithic as backup
5. Retire after stability confirmed

### Strategy 3: Feature Flags
1. Deploy fullstack
2. Use feature flags to toggle between versions
3. Test with specific users
4. Roll out to everyone
5. Remove feature flags

---

## Rollback Plan

If issues occur:

### Quick Rollback:
```bash
# Stop fullstack
docker-compose down

# Start monolithic
python3 main.py
```

### Docker Rollback:
```bash
# Use previous image version
docker-compose down
docker-compose up -d --build --force-recreate

# Or use specific version
docker run -p 8000:8000 your-registry/app:v1.0.0
```

---

## Monitoring

### Backend Metrics:
- Request count
- Response time
- Error rate
- CPU usage
- Memory usage
- API latency

### Frontend Metrics:
- Page load time
- Time to interactive
- Error rate
- User actions
- API call success rate

### Tools:
- Prometheus + Grafana
- Sentry for errors
- Google Analytics
- Cloudflare Analytics

---

## Cost Comparison

### Monolithic:
```
1 server: $50/month
Total: $50/month
```

### Fullstack:
```
Backend server: $30/month
Frontend CDN: $5/month (or free with Cloudflare/Netlify)
Total: $35/month

Savings: $15/month + better performance
```

---

## Success Criteria

Migration is successful when:

✅ All features working in fullstack
✅ Performance equal or better
✅ No critical bugs
✅ Users satisfied
✅ Monitoring in place
✅ Documentation complete
✅ Team trained
✅ Backup/restore tested

---

## Need Help?

- **Documentation**: README_FULLSTACK.md
- **API Docs**: http://localhost:8000/docs
- **Issues**: Create GitHub issue
- **Email**: support@nongtri.vn

---

**Remember**: The old monolithic version still works! You can always fall back if needed.

**Version**: 2.0.0
**Date**: November 11, 2025
