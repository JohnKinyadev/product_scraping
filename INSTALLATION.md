# Installation & Setup Guide

## ✅ Quick Installation (< 5 Minutes)

### Option 1: Automatic Setup (Recommended)

**Windows Users:**
```
1. Open File Explorer
2. Navigate to the project folder
3. Double-click: run.bat
4. Wait for automatic setup and launch
```

**macOS/Linux Users:**
```bash
cd /path/to/price_scraper_and_currency_converter
bash run.sh
```

**All Users (Python Alternative):**
```bash
python run.py
```

---

## 🔧 Manual Installation

### Step 1: System Requirements
- **Operating System**: Windows, macOS, or Linux
- **Python**: 3.8 or higher
- **Internet**: Required for scraping and API calls

### Step 2: Check Python Installation
```bash
# Check if Python is installed
python --version
# or
python3 --version
```

If Python is not installed:
- **Windows**: Download from https://www.python.org
  - ✓ Check "Add Python to PATH" during installation
- **macOS**: Use Homebrew: `brew install python3`
- **Linux**: Use package manager: `sudo apt install python3`

### Step 3: Navigate to Project
```bash
cd path/to/price_scraper_and_currency_converter
```

### Step 4: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

### Step 5: Install Dependencies
```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

### Method 1: Using Launcher Script (Easiest)
```bash
# Windows
run.bat

# macOS/Linux
bash run.sh

# All platforms
python run.py
```

### Method 2: Direct Python
```bash
# Activate virtual environment first (if created)
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

# Run application
python main.py
```

### Method 3: Using Examples
```bash
# Run example code
python examples.py
```

---

## 📋 System Requirements

### Minimum
- Python 3.8+
- 100 MB disk space
- Internet connection
- 2 GB RAM

### Recommended
- Python 3.10+
- 200 MB disk space
- Stable internet connection
- 4 GB RAM

---

## 🐛 Troubleshooting Installation

### Issue 1: "Python not found"
```
Error: 'python' is not recognized
```
**Solution**:
- Windows: Reinstall Python with "Add to PATH" checked
- macOS/Linux: Use `python3` instead of `python`
- Or add Python to PATH manually

### Issue 2: "Permission denied"
```
Error: Permission denied: 'run.sh'
```
**Solution**:
```bash
chmod +x run.sh
bash run.sh
```

### Issue 3: "ModuleNotFoundError"
```
Error: No module named 'requests'
```
**Solution**:
```bash
# Ensure virtual environment is activated
pip install -r requirements.txt
```

### Issue 4: "Virtual environment issues"
```
Error: scripts to executables are here
```
**Solution**: Delete `.venv` folder and recreate:
```bash
rm -rf .venv              # macOS/Linux
rmdir /s /q .venv         # Windows

python -m venv .venv
```

### Issue 5: "API Connection Error"
```
Error: Connection error fetching exchange rate
```
**Solution**:
- Check internet connection
- Try again in a few moments
- API may be temporarily down

---

## 📚 First Run Checklist

- [ ] Python installed (version 3.8+)
- [ ] Project folder downloaded/cloned
- [ ] Dependencies installed (run.sh, run.bat, or pip install)
- [ ] Virtual environment created (optional but recommended)
- [ ] No error messages when running
- [ ] Application menu displays

---

## 🎯 Getting Started After Installation

1. **Run**: `python main.py` or use launcher script
2. **Select**: Option `9` (Run complete workflow)
3. **Wait**: ~20 seconds for scraping
4. **Choose**: Target currency (e.g., `KES`)
5. **View**: Results in table format
6. **Save**: Export to CSV/JSON
7. **Generate**: Chart (optional)

---

## 📦 Dependency Details

### Core Dependencies
```
requests==2.31.0          # HTTP requests
beautifulsoup4==4.12.2    # HTML parsing
pandas==2.1.3             # Data manipulation
tabulate==0.9.0           # Table formatting
matplotlib==3.8.2         # Chart generation
python-dotenv==1.0.0      # Environment variables
```

### Development Dependencies (Optional)
```
pytest==7.4.3             # Testing
pylint==3.0.3             # Code linting
black==23.12.1            # Code formatting
flake8==6.1.0             # Style checking
```

### Install Development Dependencies:
```bash
pip install -r requirements-dev.txt
```

---

## 🔄 Updating Dependencies

### Check for updates:
```bash
pip list --outdated
```

### Update all packages:
```bash
pip install --upgrade -r requirements.txt
```

### Update single package:
```bash
pip install --upgrade requests
```

---

## 🌍 Offline Mode (Limited)

If internet is unavailable:
- ❌ Cannot scrape websites
- ❌ Cannot fetch exchange rates
- ✅ Can process already-saved data
- ✅ Can view previously generated charts

### Use saved data:
```python
from utils import DataHandler

handler = DataHandler()
products = handler.load_from_csv("output/products_*.csv")
# Process loaded data...
```

---

## 🚀 Advanced Installation

### Using pip with specific versions:
```bash
pip install requests==2.31.0 beautifulsoup4==4.12.2
```

### Creating requirements from existing environment:
```bash
pip freeze > requirements-custom.txt
```

### Installing from local file:
```bash
pip install --no-index --find-links=/path/to/wheels -r requirements.txt
```

---

## 🆘 Getting Help

1. **Check the error message** - Very detailed and helpful
2. **Review logs** - Shows what went wrong
3. **Consult README.md** - Comprehensive documentation
4. **Check GETTING_STARTED.md** - Quick solutions
5. **Review examples.py** - Usage patterns
6. **Check PROJECT_STRUCTURE.md** - Architecture details

---

## ✨ Verification

After installation, verify everything works:

```bash
# Test 1: Import all modules
python -c "import requests, bs4, pandas, tabulate, matplotlib; print('✓ All imports successful')"

# Test 2: Run basic scraper
python -c "from scraper import PriceScraper; print('✓ Scraper module loads')"

# Test 3: Run full application
python main.py
```

---

## 📊 Installation Summary

```
✓ Python 3.8+      Installed
✓ Dependencies     Installed
✓ Virtual Env      Created
✓ Project Files    Ready
✓ Configuration    Complete
✓ Ready to Use     YES
```

---

## 🎉 Next Steps

1. ✅ Installation complete
2. 📖 Read GETTING_STARTED.md for quick guide
3. 🚀 Run `python main.py` to start
4. 📊 Choose option 9 for complete workflow
5. 💾 Save and export your data
6. 📈 Generate charts and analyze results

---

**Installation Date**: January 2024
**Status**: ✅ Complete and Ready to Use

For detailed usage instructions, see GETTING_STARTED.md
For documentation, see README.md
For architecture details, see PROJECT_STRUCTURE.md
