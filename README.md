# Price Scraper & Currency Converter

A Python application that scrapes product prices from e-commerce websites and converts them to different currencies using free APIs.

## Features

✅ **Web Scraping**
- Scrapes 10+ products from books.toscrape.com
- Extracts product names and prices
- Error handling for connection issues
- User-friendly logging

✅ **Currency Conversion**
- Converts prices between multiple currencies (USD, GBP, EUR, KES, JPY, etc.)
- Uses free exchange rate APIs (exchangerate-api.com)
- Caches exchange rates for efficiency
- Automatic decimal formatting

✅ **Data Management**
- Save products to CSV format
- Save products to JSON format
- Load previously saved data
- Timestamp tracking for each operation

✅ **Data Visualization**
- Display products in formatted tables using tabulate
- Summary statistics (average, min, max prices)
- Bar charts comparing original vs converted prices
- Price distribution histograms

✅ **Interactive Menu**
- User-friendly command-line interface
- Step-by-step workflow
- Multiple operation options

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps

1. **Navigate to project directory**
```bash
cd path/to/price_scraper_and_currency_converter
```

2. **Create a virtual environment** (optional but recommended)
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

## Usage

### Quick Start

1. **Run the application**
```bash
python main.py
```

2. **Choose option 9 for complete workflow** (recommended for first time)
   - Automatically scrapes products
   - Converts to selected currency
   - Displays results in table format
   - Saves data to file

### Interactive Menu Options

1. **Scrape books.toscrape.com** - Fetch 10 books with prices
2. **Get available currencies** - View list of supported currencies
3. **Convert prices** - Convert scraped products to another currency
4. **Display products in table** - View data in formatted table
5. **Save products to CSV** - Export to CSV file
6. **Save products to JSON** - Export to JSON file
7. **Generate price comparison chart** - Bar chart of original vs converted prices
8. **Generate price distribution chart** - Histogram of price distribution
9. **Run complete workflow** - All steps in one go
0. **Exit** - Close application

## File Structure

```
price_scraper_and_currency_converter/
├── main.py              # Main application entry point
├── scraper.py           # Web scraping module
├── converter.py         # Currency conversion module
├── utils.py             # Data handling and visualization utilities
├── requirements.txt     # Python dependencies
├── README.md            # This file
└── output/              # Output directory for saved files (auto-created)
    ├── products_*.csv   # Exported CSV files
    ├── products_*.json  # Exported JSON files
    ├── price_comparison_*.png
    └── price_distribution_*.png
```

## How It Works

### 1. Web Scraping (scraper.py)
- Uses `requests` library to fetch web pages
- Uses `BeautifulSoup` to parse HTML
- Extracts product names and prices
- Handles errors gracefully

### 2. Currency Conversion (converter.py)
- Fetches exchange rates from free API
- Converts prices using current rates
- Caches rates to reduce API calls
- Supports 100+ currencies

### 3. Data Management (utils.py)
- Saves/loads data in CSV and JSON formats
- Uses pandas for data manipulation
- Formats tables with tabulate
- Generates charts with matplotlib

## Example Workflow

```
1. Run: python main.py
2. Choose: 9 (Complete workflow)
3. Wait for scraping to complete
4. Enter target currency: KES
5. View products in table format
6. Save to CSV
7. View generated chart
```

## Supported Currencies

The application supports 100+ currencies including:
- USD (US Dollar)
- EUR (Euro)
- GBP (British Pound)
- KES (Kenyan Shilling)
- JPY (Japanese Yen)
- INR (Indian Rupee)
- AUD (Australian Dollar)
- CAD (Canadian Dollar)
- ZAR (South African Rand)
- And many more...

To see the complete list, use option 2 in the menu.

## Error Handling

The application includes robust error handling for:
- Network connection issues
- API timeouts
- Invalid currency codes
- Missing HTML elements
- File I/O errors
- Invalid user input

All errors are logged with timestamps for debugging.

## Output Examples

### Table Format
```
╒═══════════════════════════════════╤════════════════╤══════════════════╤═════════╤════════╕
│ name                              │ original_price │ original_currency│  price  │currency│
╞═══════════════════════════════════╪════════════════╪══════════════════╪═════════╪════════╡
│ A Light in the Attic              │          51.77 │ GBP              │ 10282   │ KES    │
│ Tango with Django                 │          29.69 │ GBP              │  5920   │ KES    │
└───────────────────────────────────┴────────────────┴──────────────────┴─────────┴────────┘
```

### CSV Output
```
name,price,currency,source,timestamp,original_price,original_currency
"A Light in the Attic",10282,KES,books.toscrape.com,2024-01-15T14:30:45.123,51.77,GBP
"Tango with Django",5920,KES,books.toscrape.com,2024-01-15T14:30:46.456,29.69,GBP
```

### JSON Output
```json
[
  {
    "name": "A Light in the Attic",
    "price": 10282,
    "currency": "KES",
    "original_price": 51.77,
    "original_currency": "GBP",
    "source": "books.toscrape.com",
    "timestamp": "2024-01-15T14:30:45.123"
  }
]
```

## Logging

The application creates detailed logs showing:
- Scraping progress
- API requests and responses
- Currency conversions
- File operations
- Error messages

Logs are displayed in the console with timestamps.

## Troubleshooting

### Issue: Connection Error
**Solution**: Check your internet connection and firewall settings

### Issue: No products scraped
**Solution**: Website structure may have changed. Update selectors in scraper.py

### Issue: API rate limit exceeded
**Solution**: The application uses free tier APIs. Wait before making many requests

### Issue: matplotlib not found
**Solution**: Install matplotlib: `pip install matplotlib`

## Advanced Features

### Switching Exchange Rate APIs
Edit `converter.py`:
```python
self.api_choice = "exchangerate"  # or "fixer"
```

### Custom output directory
Edit in `main.py`:
```python
self.data_handler = DataHandler("custom_output_path")
```

### Scraping other websites
Create new methods in `PriceScraper` class similar to `scrape_books_toscrape()`

## Performance Tips

1. **Cache exchange rates** - Rates are cached to avoid redundant API calls
2. **Batch conversions** - Convert multiple products at once
3. **Filter display** - Use max_rows parameter to show limited results
4. **Use JSON format** - Faster than CSV for large datasets

## Limitations

- Scrapes 10 products (easily configurable)
- Free tier exchange rate APIs have daily limits
- Some websites may block scraping attempts
- Prices are updated at time of scraping only

## API Used

**Exchange Rate API**: https://exchangerate-api.com
- Free tier: 1,500 requests/month
- Supports 100+ currencies
- No authentication required

## Future Enhancements

- [ ] Multi-threaded scraping for speed
- [ ] Database storage (SQLite)
- [ ] Web interface (Flask/Django)
- [ ] Email notifications
- [ ] Scheduled scraping (cron jobs)
- [ ] Price change tracking
- [ ] Historical price analysis

## License

MIT License - Free to use and modify

## Support

For issues or questions, check the error messages in the console which provide detailed information about what went wrong.

---

**Created**: January 2024
**Version**: 1.0
**Python**: 3.8+
