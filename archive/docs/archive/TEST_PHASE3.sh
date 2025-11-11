#!/bin/bash
# Phase 3 Testing Script

echo "╔════════════════════════════════════════════════════════════╗"
echo "║    🧪 PHASE 3: ENHANCED RESULTS PAGE - TESTING GUIDE     ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Check files
if [ ! -f "templates/result.html" ]; then
    echo "❌ Error: templates/result.html not found"
    exit 1
fi

echo "✅ Found templates/result.html"

# Check backup
if [ -f "templates/result_old_backup.html" ]; then
    echo "✅ Backup exists: result_old_backup.html"
fi

# Check file size
RESULT_SIZE=$(wc -c < templates/result.html)
if [ "$RESULT_SIZE" -gt 15000 ]; then
    echo "✅ New result.html is $(($RESULT_SIZE / 1024))KB (modern version)"
else
    echo "⚠️  Warning: result.html seems small"
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🚀 STARTING APPLICATION..."
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📍 Application: http://localhost:8000/"
echo ""
echo "🧪 TESTING WORKFLOW:"
echo ""
echo "Step 1: Upload Image"
echo "  → Go to homepage"
echo "  → Drag/drop or select image"
echo "  → Choose plant type"
echo "  → Click 'Chẩn đoán ngay'"
echo ""
echo "Step 2: Verify Results Page"
echo "  □ Large disease name with emoji"
echo "  □ Animated confidence bar"
echo "  □ Color-coded bar (green/yellow/orange)"
echo "  □ Status badge below bar"
echo "  □ Three action buttons"
echo "  □ All probabilities with bars"
echo "  □ Top result highlighted green"
echo ""
echo "Step 3: Test Chatbot Section"
echo "  □ Click 'Tư vấn điều trị' button"
echo "  □ Chatbot section opens below"
echo "  □ Shows placeholder message"
echo "  □ 'Phase 4' notice displayed"
echo "  □ Input field is disabled"
echo "  □ Can close with X button"
echo ""
echo "Step 4: Test Other Features"
echo "  □ 'Chẩn đoán lại' → goes to homepage"
echo "  □ Error handling (upload invalid file)"
echo "  □ Mobile view (resize browser)"
echo ""
echo "📊 CONFIDENCE BAR COLORS:"
echo "  • ≥80%  → Green   (High confidence)"
echo "  • 60-79% → Yellow  (Medium confidence)"
echo "  • <60%  → Orange  (Low confidence)"
echo ""
echo "💡 EXPECTED FEATURES:"
echo "  ✅ Beautiful gradient design"
echo "  ✅ Animated slide-in effect"
echo "  ✅ Responsive on all screens"
echo "  ✅ Chatbot placeholder ready"
echo "  ✅ Quick action buttons"
echo "  ✅ Sorted probabilities"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Press Ctrl+C to stop when testing is complete"
echo ""
echo "Starting in 3 seconds..."
sleep 1
echo "2..."
sleep 1
echo "1..."
sleep 1
echo ""

# Start application
python3 main.py
