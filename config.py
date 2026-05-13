"""
Configuration Module
Customize scraper and converter settings
"""

# ============================================
# SCRAPER CONFIGURATION
# ============================================

SCRAPER_SETTINGS = {
    # Request timeout in seconds
    "timeout": 10,
    
    # Number of products to scrape
    "products_limit": 10,
    
    # User agent for requests
    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    
    # Retry attempts for failed requests
    "retry_attempts": 3,
    
    # Delay between requests (seconds)
    "request_delay": 0.5,
}

# ============================================
# CURRENCY CONVERTER CONFIGURATION
# ============================================

CONVERTER_SETTINGS = {
    # Which API to use: "exchangerate" or "fixer"
    "api_choice": "exchangerate",
    
    # Cache exchange rates
    "use_cache": True,
    
    # Request timeout
    "timeout": 10,
    
    # Default source currency
    "default_source_currency": "USD",
    
    # Default target currency
    "default_target_currency": "KES",
    
    # Round converted prices to decimal places
    "decimal_places": 2,
}

# ============================================
# DATA HANDLER CONFIGURATION
# ============================================

DATA_HANDLER_SETTINGS = {
    # Output directory for saved files
    "output_dir": "output",
    
    # Default file format: "csv", "json", or "both"
    "default_format": "both",
    
    # Include timestamp in filename
    "include_timestamp": True,
    
    # CSV encoding
    "csv_encoding": "utf-8",
    
    # JSON pretty print
    "json_pretty_print": True,
}

# ============================================
# CHART GENERATION CONFIGURATION
# ============================================

CHART_SETTINGS = {
    # Chart size (width, height) in inches
    "figure_size": (12, 6),
    
    # DPI (resolution)
    "dpi": 300,
    
    # Chart style
    "style": "default",
    
    # Save charts automatically
    "auto_save": True,
    
    # Color scheme
    "color_scheme": "tab10",
}

# ============================================
# LOGGING CONFIGURATION
# ============================================

LOGGING_SETTINGS = {
    # Log level: DEBUG, INFO, WARNING, ERROR, CRITICAL
    "level": "INFO",
    
    # Log format
    "format": "%(asctime)s - %(levelname)s - %(message)s",
    
    # Save logs to file
    "save_to_file": False,
    
    # Log file name
    "log_file": "app.log",
}

# ============================================
# WEBSITES TO SCRAPE
# ============================================

WEBSITES = {
    "books": {
        "name": "Books to Scrape",
        "url": "https://books.toscrape.com",
        "currency": "GBP",
    },
    "jumia": {
        "name": "Jumia Kenya",
        "url": "https://www.jumia.co.ke",
        "currency": "KES",
    },
}

# ============================================
# POPULAR CURRENCIES
# ============================================

POPULAR_CURRENCIES = [
    "USD",  # US Dollar
    "EUR",  # Euro
    "GBP",  # British Pound
    "JPY",  # Japanese Yen
    "KES",  # Kenyan Shilling
    "INR",  # Indian Rupee
    "ZAR",  # South African Rand
    "AUD",  # Australian Dollar
    "CAD",  # Canadian Dollar
    "CHF",  # Swiss Franc
    "CNY",  # Chinese Yuan
    "SGD",  # Singapore Dollar
    "HKD",  # Hong Kong Dollar
    "NZD",  # New Zealand Dollar
    "SEK",  # Swedish Krona
]

# ============================================
# HELPER FUNCTIONS
# ============================================

def get_setting(section, key, default=None):
    """
    Get a configuration setting
    
    Args:
        section: Configuration section name
        key: Setting key
        default: Default value if not found
    
    Returns:
        Configuration value or default
    """
    settings_map = {
        "scraper": SCRAPER_SETTINGS,
        "converter": CONVERTER_SETTINGS,
        "data_handler": DATA_HANDLER_SETTINGS,
        "chart": CHART_SETTINGS,
        "logging": LOGGING_SETTINGS,
    }
    
    section_settings = settings_map.get(section, {})
    return section_settings.get(key, default)


def update_setting(section, key, value):
    """
    Update a configuration setting
    
    Args:
        section: Configuration section name
        key: Setting key
        value: New value
    """
    settings_map = {
        "scraper": SCRAPER_SETTINGS,
        "converter": CONVERTER_SETTINGS,
        "data_handler": DATA_HANDLER_SETTINGS,
        "chart": CHART_SETTINGS,
        "logging": LOGGING_SETTINGS,
    }
    
    if section in settings_map:
        settings_map[section][key] = value


# ============================================
# EXAMPLE USAGE
# ============================================

if __name__ == "__main__":
    # Get a setting
    timeout = get_setting("scraper", "timeout")
    print(f"Scraper timeout: {timeout}")
    
    # Update a setting
    update_setting("scraper", "timeout", 15)
    print(f"Updated timeout to: {get_setting('scraper', 'timeout')}")
    
    # View all settings
    print("\nAll Popular Currencies:")
    print(", ".join(POPULAR_CURRENCIES))
