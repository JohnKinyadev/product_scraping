# Quick Reference Guide

## 🚀 Start Here (2 Steps)

```bash
# Step 1: Navigate to project
cd /path/to/price_scraper_and_currency_converter

# Step 2: Run application (Windows, macOS, or Linux)
python main.py
# OR
python run.py
# OR (Windows only)
run.bat
# OR (macOS/Linux only)
bash run.sh
```

---

## 📋 Main Menu Options

```
1. Scrape books.toscrape.com      → Get 10 books with prices (GBP)
2. Get available currencies        → List all 100+ supported currencies
3. Convert prices                  → Convert to target currency
4. Display products in table       → View data in formatted table
5. Save products to CSV           → Export to spreadsheet format
6. Save products to JSON          → Export to portable JSON format
7. Generate comparison chart      → Create bar chart (original vs converted)
8. Generate distribution chart    → Create price distribution histogram
9. Run complete workflow          → Recommended: scrape + convert + save
0. Exit                           → Close application
```

---

## 💡 Common Workflows

### Workflow 1: Quick Complete Run
```
1. Select: 9
2. Wait 20 seconds
3. Enter currency: KES
4. Choose: Save (csv or both)
5. Choose: Generate chart (yes)
6. Done!
```

### Workflow 2: Manual Step-by-Step
```
1. Scrape (Option 1)
2. View currencies (Option 2)
3. Convert (Option 3)
4. Display (Option 4)
5. Save (Option 5 or 6)
6. Chart (Option 7)
```

### Workflow 3: Batch Conversion
```
1. Scrape once (Option 1)
2. Convert to USD (Option 3)
3. Convert to EUR (Option 3 again)
4. Convert to KES (Option 3 again)
5. Save all conversions (Option 5 or 6)
```

---

## 💻 Code Examples

### Example 1: Minimal (3 lines)
```python
from scraper import PriceScraper
from converter import CurrencyConverter

products = PriceScraper().scrape_books_toscrape()
converted = CurrencyConverter().convert_products(products, "KES")
print(f"Done! Converted {len(converted)} products")
```

### Example 2: Complete (10 lines)
```python
from scraper import PriceScraper
from converter import CurrencyConverter
from utils import DataHandler, TableFormatter

scraper = PriceScraper()
products = scraper.scrape_books_toscrape()

converter = CurrencyConverter()
converted = converter.convert_products(products, "EUR")

handler = DataHandler()
handler.save_to_csv(converted)

print(TableFormatter.display_products(converted))
```

### Example 3: With Charts
```python
from scraper import PriceScraper
from converter import CurrencyConverter
from utils import ChartGenerator

products = PriceScraper().scrape_books_toscrape()
converted = CurrencyConverter().convert_products(products, "KES")

ChartGenerator.plot_price_comparison(converted, save_path="output/chart.png")
print("Chart saved!")
```

---

## 📊 Supported Currencies

### Common Currencies
```
USD - US Dollar           EUR - Euro
GBP - British Pound       JPY - Japanese Yen
KES - Kenyan Shilling     INR - Indian Rupee
ZAR - South African Rand  AUD - Australian Dollar
CAD - Canadian Dollar     CHF - Swiss Franc
```

### View All
```
- Use Menu Option 2 to see all 100+ supported currencies
- Or check config.py: POPULAR_CURRENCIES
```

---

## 📁 Output Files

### Location
```
output/
├── products_20240115_143045.csv      ← Use in Excel/Sheets
├── products_20240115_143045.json     ← Portable data format
├── price_comparison_KES.png          ← Bar chart
└── price_distribution_*.png          ← Histogram
```

### File Details
```
CSV:   name, price, currency, source, timestamp
JSON:  Same data in JSON format
PNG:   High-resolution charts (300 dpi)
```

---

## 🔧 Configuration Quick Reference

### File: config.py
```python
# Scraper
SCRAPER_SETTINGS["timeout"] = 10           # Request timeout
SCRAPER_SETTINGS["products_limit"] = 10    # Number of products

# Converter
CONVERTER_SETTINGS["default_target_currency"] = "KES"

# Charts
CHART_SETTINGS["figure_size"] = (12, 6)    # Width, height
CHART_SETTINGS["dpi"] = 300                # Resolution

# Data Handler
DATA_HANDLER_SETTINGS["output_dir"] = "output"
```

---

## 🐛 Troubleshooting Quick Fixes

| Problem | Solution |
|---------|----------|
| Python not found | Install Python 3.8+ or use `python3` |
| ModuleNotFoundError | Run `pip install -r requirements.txt` |
| Connection error | Check internet connection |
| No products | Website structure changed, try again |
| API rate limited | Wait 1 hour before retrying |
| Permission denied (bash) | Run `chmod +x run.sh` |
| Virtual env error | Delete `.venv` and recreate |

---

## 📚 Documentation Files

```
README.md              ← Full documentation
GETTING_STARTED.md     ← Quick start guide (detailed)
INSTALLATION.md        ← Setup instructions
PROJECT_STRUCTURE.md   ← Architecture & details
Quick_Reference.md     ← This file
```

---

## ⌨️ Keyboard Shortcuts

```
Ctrl+C  - Stop program
Ctrl+Z  - (Windows) Stop program
Enter   - Submit menu choice
Backspace - Delete character when typing
```

---

## 🎯 Performance Tips

```
✓ Cache enabled by default (faster repeated conversions)
✓ Virtual env recommended (cleaner system)
✓ Use JSON format for large datasets (faster)
✓ Generate charts after batch work (more efficient)
✓ Clear cache if rates changed: config.py > converter.clear_cache()
```

---

## 🌐 APIs Used

### Exchange Rate API
- **URL**: https://exchangerate-api.com/v4/latest/
- **Free Tier**: 1,500 requests/month
- **No Key Required**: Just works!
- **Speed**: < 1 second per request

---

## 📊 Data Structure

### Product Dictionary
```python
{
    'name': 'A Light in the Attic',
    'price': 10282,           # Converted price
    'currency': 'KES',        # Target currency
    'original_price': 51.77,  # Original price
    'original_currency': 'GBP',
    'source': 'books.toscrape.com',
    'timestamp': '2024-01-15T14:30:45.123'
}
```

---

## 🔄 Command Line Usage

### One-liner Examples
```bash
# Scrape and show products
python -c "from scraper import PriceScraper; p=PriceScraper(); print(len(p.scrape_books_toscrape()))"

# Show available currencies
python -c "from converter import CurrencyConverter; c=CurrencyConverter(); print(c.get_available_currencies()[:10])"

# Convert products
python -c "from scraper import PriceScraper; from converter import CurrencyConverter; p=PriceScraper().scrape_books_toscrape(); c=CurrencyConverter().convert_products(p, 'KES'); print(len(c))"
```

---

## 💾 Batch Operations

### Convert to Multiple Currencies
```python
from scraper import PriceScraper
from converter import CurrencyConverter
from utils import DataHandler

scraper = PriceScraper()
products = scraper.scrape_books_toscrape()

handler = DataHandler()
for currency in ["USD", "EUR", "KES", "JPY"]:
    converted = CurrencyConverter().convert_products(products, currency)
    handler.save_to_csv(converted, f"products_{currency}.csv")
```

---

## 📈 Chart Generation

### Quick Chart
```python
from utils import ChartGenerator
from scraper import PriceScraper
from converter import CurrencyConverter

products = PriceScraper().scrape_books_toscrape()
converted = CurrencyConverter().convert_products(products, "KES")
ChartGenerator.plot_price_comparison(converted, save_path="chart.png")
```

---

## 🔐 Error Messages & Meanings

```
ConnectionError          → Internet/Network problem
Timeout                  → Took too long (network slow)
HTTPError                → Website returned error
ConnectionRefused        → Server refused connection
ModuleNotFoundError      → Dependency not installed
FileNotFoundError        → Output file path invalid
ValueError               → Invalid input data
```

---

## 🎓 Learning Path

1. **Start**: Run `python main.py` option 9
2. **Explore**: Try each menu option manually
3. **Learn**: Read GETTING_STARTED.md
4. **Study**: Review examples.py
5. **Customize**: Modify config.py
6. **Extend**: Add new features to scraper.py

---

## 📞 Quick Help Commands

```bash
# Test installation
python -c "import requests, bs4, pandas; print('OK')"

# Check Python version
python --version

# List installed packages
pip list

# Check project files
ls -la
# or (Windows)
dir
```

---

## 🎯 Next Actions

1. ✅ Install: `pip install -r requirements.txt`
2. ✅ Run: `python main.py`
3. ✅ Choose: Option 9
4. ✅ Export: Save as CSV/JSON
5. ✅ Analyze: View in Excel/Google Sheets
6. ✅ Extend: Add custom features

---

**Quick Reference Version**: 1.0
**Last Updated**: January 2024
**Status**: ✅ Ready to Use

For more help: See README.md or GETTING_STARTED.md
