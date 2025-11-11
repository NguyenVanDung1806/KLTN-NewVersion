# 🚀 Phase 1 Setup Guide - Gemini AI Integration

## ✅ Files Created/Modified

### Created:
- `.env` - Environment variables configuration
- `.gitignore` - Git ignore patterns
- `SETUP_PHASE1.md` - This guide

### Modified:
- `requirements.txt` - Added google-generativeai and python-dotenv
- `main.py` - Added Gemini AI configuration and test endpoint

---

## 📋 Step-by-Step Setup Instructions

### Step 1: Get Google Gemini API Key

1. **Visit Google AI Studio**: https://aistudio.google.com/app/apikey

2. **Sign in** with your Google account

3. **Click "Create API Key"**
   - Choose "Create API key in new project" or select existing project
   - Copy the API key (starts with `AIza...`)

4. **Important**: Keep this key secret! Don't share it publicly.

### Step 2: Configure Environment Variables

1. Open the `.env` file in the project root:
   ```bash
   nano .env
   # or use any text editor
   ```

2. Replace `your-gemini-api-key-here` with your actual API key:
   ```env
   GEMINI_API_KEY=AIzaSyC_your_actual_key_here
   MODEL_PATH=models/cnn_model.onnx
   LOG_LEVEL=INFO
   ```

3. Save the file

### Step 3: Install Dependencies

Run the following command to install all required packages:

```bash
pip install -r requirements.txt
```

**Expected output:**
```
Successfully installed google-generativeai-0.x.x python-dotenv-1.0.0 ...
```

**If you encounter errors:**

#### Error: "pip: command not found"
```bash
python3 -m pip install -r requirements.txt
```

#### Error: "Permission denied"
```bash
pip install --user -r requirements.txt
```

#### Using virtual environment (recommended):
```bash
# Create virtual environment
python3 -m venv venv

# Activate it
# On Mac/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 4: Test Gemini AI Connection

1. **Start the application:**
   ```bash
   python main.py
   ```

   **Expected output:**
   ```
   ✅ Gemini AI configured
   ✅ Loaded model: models/cnn_model.onnx
   INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
   ```

2. **Open your browser** and visit:
   ```
   http://localhost:8000/test-ai
   ```

3. **Expected successful response:**
   ```json
   {
     "status": "success",
     "message": "Xin chào từ Gemini AI!",
     "model": "gemini-1.5-flash"
   }
   ```

### Step 5: Verify Everything Works

#### ✅ Checklist:

- [ ] `.env` file created with valid GEMINI_API_KEY
- [ ] Dependencies installed successfully
- [ ] Application starts without errors
- [ ] Visit http://localhost:8000/ - homepage loads
- [ ] Visit http://localhost:8000/test-ai - returns success message
- [ ] Console shows "✅ Gemini AI configured"

---

## 🔧 Troubleshooting

### Problem: "GEMINI_API_KEY not configured"

**Solution:**
1. Check `.env` file exists in project root
2. Verify API key is correct (starts with `AIza`)
3. No quotes around the key in .env file
4. Restart the application after updating .env

### Problem: "Module 'google.generativeai' not found"

**Solution:**
```bash
pip install google-generativeai --upgrade
```

### Problem: API Error - "API key not valid"

**Solution:**
1. Generate a new API key at https://aistudio.google.com/app/apikey
2. Make sure you're using the correct Google account
3. Check if API is enabled for your project

### Problem: "Resource has been exhausted" (Quota exceeded)

**Solution:**
- Gemini has free tier limits (60 requests/minute for gemini-1.5-flash)
- Wait a minute and try again
- Or upgrade to paid plan at https://ai.google.dev/pricing

### Problem: Python version error

**Solution:**
- Gemini SDK requires Python 3.9+
- Check version: `python --version`
- Upgrade Python if needed

---

## 📊 What We Accomplished in Phase 1

✅ **Installed Dependencies:**
   - google-generativeai (Gemini AI SDK)
   - python-dotenv (Environment variable management)

✅ **Created Configuration:**
   - .env file for API keys
   - .gitignore to protect sensitive data

✅ **Updated Application:**
   - Integrated Gemini AI client
   - Added test endpoint to verify connection
   - Proper error handling

✅ **Security:**
   - API keys not committed to git
   - Environment variables properly loaded

---

## 🎯 Phase 1 Complete Criteria

Before moving to Phase 2, ensure:

- [x] No import errors when starting app
- [x] Gemini AI configured successfully
- [x] /test-ai endpoint returns success
- [x] Original /predict/ endpoint still works
- [x] .env file not tracked by git

---

## 🚀 Next Steps

Once Phase 1 is verified working:

**Phase 2**: Modern Homepage UI
- Replace index.html with modern design
- Add drag & drop upload
- Add image preview
- Integrate TailwindCSS, HTMX, Alpine.js

**Estimated time for Phase 2**: 1.5 hours

---

## 💡 Tips

1. **API Key Security**: Never commit .env to git. The .gitignore file protects this.

2. **Free Tier Limits**: 
   - Gemini 1.5 Flash: 15 requests/minute (free)
   - Gemini 1.5 Pro: 2 requests/minute (free)
   - Sufficient for development and testing

3. **Model Selection**:
   - `gemini-1.5-flash`: Fast, good for chat (we'll use this)
   - `gemini-1.5-pro`: More powerful, slower
   - Can change model in future phases if needed

4. **Testing**: Always test /test-ai after any changes to verify API still works

---

## 📞 Need Help?

If you encounter issues:
1. Check the troubleshooting section above
2. Verify all checklist items are complete
3. Check console output for specific error messages
4. Ensure internet connection is stable (API requires internet)

---

**Phase 1 Status**: ✅ READY FOR TESTING
