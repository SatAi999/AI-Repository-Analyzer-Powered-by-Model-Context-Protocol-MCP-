#!/bin/bash
# macOS/Linux Quick Launch Script for AI Repository Analyzer

echo "========================================"
echo "  AI Repository Analyzer"
echo "  Quick Launch"
echo "========================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Virtual environment not found!"
    echo "Please run: python setup.py"
    echo ""
    exit 1
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Launch Streamlit
echo ""
echo "Launching Streamlit UI..."
echo ""
echo "The app will open in your browser at: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

streamlit run app.py
