#!/bin/bash
# Phase 2 Testing Script

echo "╔════════════════════════════════════════════════════════╗"
echo "║     🧪 PHASE 2: MODERN HOMEPAGE - TESTING GUIDE      ║"
echo "╚════════════════════════════════════════════════════════╝"
echo ""

# Check if we're in the right directory
if [ ! -f "main.py" ]; then
    echo "❌ Error: Please run this script from the project root directory"
    exit 1
fi

echo "✅ Found main.py"
echo ""

# Check if new index.html exists
if [ ! -f "templates/index.html" ]; then
    echo "❌ Error: templates/index.html not found"
    exit 1
fi

echo "✅ Found templates/index.html"
echo ""

# Check file size (new version should be larger)
INDEX_SIZE=$(wc -c < templates/index.html)
if [ "$INDEX_SIZE" -gt 10000 ]; then
    echo "✅ New index.html is $(($INDEX_SIZE / 1024))KB (modern version)"
else
    echo "⚠️  Warning: index.html seems small - might be old version"
fi
echo ""

# Check if backup exists
if [ -f "templates/index_old_backup.html" ]; then
    echo "✅ Backup exists: index_old_backup.html"
else
    echo "ℹ️  No backup found (that's okay)"
fi
echo ""

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🚀 STARTING APPLICATION..."
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📍 Application will start on: http://localhost:8000/"
echo ""
echo "🧪 TESTING CHECKLIST:"
echo ""
echo "1. Visual Check:"
echo "   □ Modern gradient background (green shades)"
echo "   □ Floating plant emoji 🌿 (animated)"
echo "   □ \"Bác Sĩ Cây Trồng AI\" title with gradient"
echo "   □ Three feature cards at bottom"
echo ""
echo "2. Upload Features:"
echo "   □ Drag & drop area with dashed border"
echo "   □ Drag image → preview appears"
echo "   □ Click area → file picker opens"
echo "   □ Preview shows with X button"
echo "   □ Click X → preview disappears"
echo ""
echo "3. Form Features:"
echo "   □ Plant dropdown with emojis (14 types)"
echo "   □ Button disabled until form complete"
echo "   □ Submit → loading spinner appears"
echo "   □ \"Đang phân tích ảnh...\" message"
echo ""
echo "4. Mobile Features (resize browser):"
echo "   □ Hamburger menu (☰) appears"
echo "   □ Click hamburger → menu slides in"
echo "   □ All features work on mobile"
echo ""
echo "5. Responsive:"
echo "   □ Desktop (1024px+): Horizontal nav"
echo "   □ Tablet (768-1023px): Condensed nav"
echo "   □ Mobile (<768px): Hamburger menu"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Press Ctrl+C to stop the application when testing is complete"
echo ""
echo "Starting in 3 seconds..."
sleep 1
echo "2..."
sleep 1
echo "1..."
sleep 1
echo ""

# Start the application
python3 main.py
