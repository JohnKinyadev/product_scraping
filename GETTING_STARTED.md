# Getting Started - Quick Guide

## 🚀 Quick Start (2 Minutes)

### Windows Users
1. **Double-click** `run.bat` file
2. Wait for dependencies to install
3. The application will start automatically

### macOS/Linux Users
1. Open terminal in this directory
2. Run: `bash run.sh`
3. Wait for dependencies to install
4. The application will start automatically

### All Users (Alternative)
```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

---

## 📖 Step-by-Step Guide

### Step 1: Complete Workflow (Recommended for First Time)
```
1. Run the application (see Quick Start above)
2. Select option: 9 (Run complete workflow)
3. Wait 10-20 seconds for scraping to complete
4. Enter target currency: KES (or USD, EUR, etc.)
5. Wait for conversion to complete
6. View results in table format
7. Choose to save (CSV/JSON or both)
8. Choose to generate chart
```

**Result**: You'll have product data with converted prices, saved to file!

---

### Step 2: Manual Workflow (If You Prefer)

```
1. Run: python main.py
2. Select: 1 (Scrape books.toscrape.com)
   ✓ Wait for 10 products to be scraped
3. Select: 2 (Get available currencies)
   ✓ View all 100+ supported currencies
4. Select: 3 (Convert prices to another currency)
   ✓ Enter: KES (or your choice)
5. Select: 4 (Display products in table)
   ✓ See beautiful formatted table
6. Select: 5 or 6 (Save to CSV or JSON)
   ✓ Data saved to output/ folder
7. Select: 7 (Generate comparison chart)
   ✓ Chart saved to output/ folder
```

---

## 💾 Output Files

After running, check the `output/` folder:

### CSV Files
```
products_20240115_143045.csv
- Contains: name, price, currency, source, timestamp
- Open with: Excel, Google Sheets, or any text editor
```

### JSON Files
```
products_20240115_143045.json
- Contains: structured product data
- Open with: Text editor or JSON viewer
```

### Chart Files
```
price_comparison_*.png
price_distribution_*.png
- View with: Image viewer or web browser
```

---

## 🎯 Common Tasks

### Task: Scrape and Convert to Different Currencies

```python
from scraper import PriceScraper
from converter import CurrencyConverter
from utils import DataHandler, TableFormatter

# 1. Scrape
scraper = PriceScraper()
products = scraper.scrape_books_toscrape()

# 2. Convert
converter = CurrencyConverter()
converted = converter.convert_products(products, "KES")

# 3. Save
data_handler = DataHandler()
data_handler.save_to_csv(converted)

# 4. Display
table = TableFormatter.display_products(converted)
print(table)
```

### Task: Get Available Currencies
```python
from converter import CurrencyConverter

converter = CurrencyConverter()
currencies = converter.get_available_currencies()
print(currencies)
```

### Task: Generate Charts
```python
from scraper import PriceScraper
from converter import CurrencyConverter
from utils import ChartGenerator

scraper = PriceScraper()
products = scraper.scrape_books_toscrape()

converter = CurrencyConverter()
converted = converter.convert_products(products, "EUR")

ChartGenerator.plot_price_comparison(
    converted,
    "Price Comparison",
    "output/my_chart.png"
)
```

---

## 🛠️ Troubleshooting

### Problem: "Connection Error"
- **Cause**: Internet connection issue
- **Solution**: Check your WiFi/internet connection and try again

### Problem: "ModuleNotFoundError"
- **Cause**: Dependencies not installed
- **Solution**: 
  ```bash
  pip install -r requirements.txt
  ```

### Problem: "No products scraped"
- **Cause**: Website may have changed structure
- **Solution**: Update selectors in `scraper.py` or try running again

### Problem: "API Error / Rate Limited"
- **Cause**: Too many API requests
- **Solution**: Wait a few minutes before trying again

### Problem: "Cannot find python"
- **Cause**: Python not in system PATH
- **Solution**: 
  - Windows: Reinstall Python with "Add to PATH" option checked
  - macOS/Linux: Use `python3` instead of `python`

---

## 📊 Understanding the Output

### Table Format
```
╒═══════════════════════════════╤════════════════╤══════════════════╤═════════╤════════╕
│ name                          │ original_price │ original_currency│  price  │currency│
╞═══════════════════════════════╪════════════════╪══════════════════╪═════════╪════════╡
│ A Light in the Attic          │          51.77 │ GBP              │  10282  │ KES    │
│ Tango with Django             │          29.69 │ GBP              │   5920  │ KES    │
│ The Requiem Red               │          22.65 │ GBP              │   4520  │ KES    │
└───────────────────────────────┴────────────────┴──────────────────┴─────────┴────────┘
```

**Columns:**
- `name`: Product/book title
- `original_price`: Price from website
- `original_currency`: Original currency (GBP)
- `price`: Converted price
- `currency`: Target currency

### Summary Statistics
```
=== SUMMARY ===
Total Products: 10
Average Price: 7284.50 KES
Min Price: 3620.00 KES
Max Price: 12980.00 KES
Target Currency: KES
```

---

## 🔗 Using the APIs

### Exchange Rate API (Used by default)
- **Website**: https://exchangerate-api.com
- **Free Tier**: 1,500 requests/month
- **No key required**: Works out of the box

### Supported Currencies
See `converter.py` - supports 100+ currencies including:
- Major: USD, EUR, GBP, JPY, CHF
- African: KES, ZAR, NGN, GHS, UGX
- Asian: INR, CNY, SGD, HKD, IDR
- And many more...

---

## 📝 Example Code

### Minimal Example
```python
from scraper import PriceScraper
from converter import CurrencyConverter

# Scrape and convert in 3 lines
scraper = PriceScraper()
products = scraper.scrape_books_toscrape()
converted = CurrencyConverter().convert_products(products, "KES")
print(f"Success! Converted {len(converted)} products")
```

### Full Example with Logging
```python
import logging
from scraper import PriceScraper
from converter import CurrencyConverter
from utils import DataHandler, TableFormatter

# Setup
logging.basicConfig(level=logging.INFO)

# Scrape
print("Scraping...")
scraper = PriceScraper()
products = scraper.scrape_books_toscrape()

# Convert
print("Converting...")
converter = CurrencyConverter()
converted = converter.convert_products(products, "EUR")

# Save
print("Saving...")
handler = DataHandler()
handler.save_to_csv(converted)

# Display
print("Results:")
print(TableFormatter.display_products(converted))
TableFormatter.print_summary(converted)
```

---

## 🎓 Learning Path

1. **Start with**: `main.py` - Interactive menu approach
2. **Then try**: Examples in `examples.py`
3. **Finally**: Modify `scraper.py` to scrape other websites

---

## 📚 Documentation

- **Full README**: See `README.md` for comprehensive documentation
- **Code Examples**: See `examples.py` for code samples
- **API Documentation**: See docstrings in `scraper.py`, `converter.py`, `utils.py`

---

## 🎯 Next Steps

1. ✅ Run the quick workflow
2. ✅ Explore different currency conversions
3. ✅ Generate and view charts
4. ✅ Export data and use in Excel/Google Sheets
5. ✅ Modify code to scrape different websites
6. ✅ Integrate into your own projects

---

## 💡 Tips

- The app creates an `output/` folder automatically
- All timestamps are in ISO 8601 format (easily sortable)
- Charts are high-resolution PNG (300 dpi)
- CSV can be opened in Excel/Sheets, JSON is portable
- Virtual environment keeps your system clean

---

**Still stuck?** Check the error messages - they're detailed and helpful!

For more help, see README.md or inspect the code comments.

Enjoy! 🎉
