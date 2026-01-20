#!/bin/bash

# Quick Start Script for AI Job Market Analytics Dashboard
# macOS/Linux Shell Script

echo ""
echo "========================================"
echo "  AI Job Market Analytics Dashboard"
echo "  Quick Start Setup"
echo "========================================"
echo ""

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8+ from https://www.python.org/"
    exit 1
fi

echo "[1/5] Python version:"
python3 --version
echo ""

# Create virtual environment
echo "[2/5] Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "Virtual environment created: venv/"
else
    echo "Virtual environment already exists: venv/"
fi
echo ""

# Activate virtual environment
echo "[3/5] Activating virtual environment..."
source venv/bin/activate
echo "Virtual environment activated"
echo ""

# Install dependencies
echo "[4/5] Installing dependencies..."
pip install --upgrade pip > /dev/null 2>&1
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo "Dependencies installed successfully!"
echo ""

# Launch Streamlit app
echo "[5/5] Launching Streamlit dashboard..."
echo ""
echo "Opening browser to: http://localhost:8501"
echo ""
streamlit run app.py
