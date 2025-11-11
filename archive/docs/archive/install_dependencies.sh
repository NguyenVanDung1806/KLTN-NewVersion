#!/bin/bash
# Installation script for Phase 1 dependencies

echo "🚀 Installing Phase 1 dependencies..."
echo ""

# Try to install packages
python3 -m pip install --break-system-packages google-generativeai python-dotenv

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Dependencies installed successfully!"
    echo ""
    echo "Next steps:"
    echo "1. Update your .env file with your Gemini API key"
    echo "2. Run: python3 main.py"
    echo "3. Visit: http://localhost:8000/test-ai"
else
    echo ""
    echo "❌ Installation failed. Please try manually:"
    echo ""
    echo "Option 1 - With --break-system-packages:"
    echo "  python3 -m pip install --break-system-packages google-generativeai python-dotenv"
    echo ""
    echo "Option 2 - Create virtual environment (recommended):"
    echo "  python3 -m venv venv"
    echo "  source venv/bin/activate"
    echo "  pip install -r requirements.txt"
fi
