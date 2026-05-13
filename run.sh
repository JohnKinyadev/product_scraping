#!/bin/bash
# Quick Run Script for macOS/Linux
# Checks dependencies and runs the Price Scraper application

echo ""
echo "========================================================"
echo "PRICE SCRAPER & CURRENCY CONVERTER"
echo "========================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3.8+ from https://www.python.org"
    exit 1
fi

echo "Checking environment..."

# Check Python version
PYTHON_VERSION=$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
echo "Python version: $PYTHON_VERSION"

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
    if [ $? -ne 0 ]; then
        echo "Error: Could not create virtual environment"
        exit 1
    fi
fi

echo "Activating virtual environment..."
source .venv/bin/activate

echo "Installing dependencies..."
pip install -q -r requirements.txt
if [ $? -ne 0 ]; then
    echo "Error: Could not install dependencies"
    exit 1
fi

echo ""
echo "========================================================"
echo "Starting application..."
echo "========================================================"
echo ""

python main.py

# Deactivate virtual environment on exit
deactivate 2>/dev/null || true
