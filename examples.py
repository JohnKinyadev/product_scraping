"""
Example Usage Script
Demonstrates how to use the scraper, converter, and utilities
"""

from scraper import PriceScraper
from converter import CurrencyConverter
from utils import DataHandler, TableFormatter, ChartGenerator

def example_1_basic_scraping():
    """Example 1: Basic scraping"""
    print("\n=== EXAMPLE 1: Basic Scraping ===")
    
    scraper = PriceScraper()
    products = scraper.scrape_books_toscrape()
    
    print(f"Scraped {len(products)} products:")
    for product in products[:3]:
        print(f"  - {product['name']}: £{product['price']}")


def example_2_currency_conversion():
    """Example 2: Currency conversion"""
    print("\n=== EXAMPLE 2: Currency Conversion ===")
    
    # Get sample products
    scraper = PriceScraper()
    products = scraper.scrape_books_toscrape()
    
    # Convert to KES
    converter = CurrencyConverter()
    converted = converter.convert_products(products, "KES")
    
    print(f"Converted {len(converted)} products to KES:")
    for product in converted[:2]:
        print(f"  - {product['name']}")
        print(f"    Original: £{product['original_price']}")
        print(f"    Converted: KES {product['price']}")


def example_3_save_and_display():
    """Example 3: Save data and display table"""
    print("\n=== EXAMPLE 3: Save and Display ===")
    
    # Get and convert products
    scraper = PriceScraper()
    products = scraper.scrape_books_toscrape()
    
    converter = CurrencyConverter()
    converted = converter.convert_products(products, "USD")
    
    # Save to file
    data_handler = DataHandler()
    csv_path = data_handler.save_to_csv(converted)
    json_path = data_handler.save_to_json(converted)
    
    print(f"Saved to CSV: {csv_path}")
    print(f"Saved to JSON: {json_path}")
    
    # Display in table
    print("\nProducts Table:")
    table = TableFormatter.display_products(converted)
    print(table)
    
    # Print summary
    TableFormatter.print_summary(converted)


def example_4_create_charts():
    """Example 4: Generate charts"""
    print("\n=== EXAMPLE 4: Generate Charts ===")
    
    # Get and convert products
    scraper = PriceScraper()
    products = scraper.scrape_books_toscrape()
    
    converter = CurrencyConverter()
    converted = converter.convert_products(products, "EUR")
    
    # Generate comparison chart
    ChartGenerator.plot_price_comparison(
        converted,
        "Price Comparison (GBP → EUR)",
        "output/example_comparison.png"
    )
    print("✓ Saved comparison chart to output/example_comparison.png")
    
    # Generate distribution chart
    ChartGenerator.plot_price_distribution(
        converted,
        "output/example_distribution.png"
    )
    print("✓ Saved distribution chart to output/example_distribution.png")


def example_5_available_currencies():
    """Example 5: Get available currencies"""
    print("\n=== EXAMPLE 5: Available Currencies ===")
    
    converter = CurrencyConverter()
    currencies = converter.get_available_currencies()
    
    print(f"Found {len(currencies)} available currencies:")
    print(", ".join(currencies[:20]))
    if len(currencies) > 20:
        print(f"... and {len(currencies) - 20} more")


def example_6_batch_conversion():
    """Example 6: Batch conversion to multiple currencies"""
    print("\n=== EXAMPLE 6: Batch Conversion ===")
    
    scraper = PriceScraper()
    products = scraper.scrape_books_toscrape()
    
    converter = CurrencyConverter()
    target_currencies = ["USD", "EUR", "KES", "JPY"]
    
    data_handler = DataHandler()
    
    for currency in target_currencies:
        print(f"\nConverting to {currency}...")
        converted = converter.convert_products(products, currency)
        
        # Save each conversion
        csv_path = data_handler.save_to_csv(
            converted, 
            f"products_{currency}.csv"
        )
        print(f"  ✓ Saved {len(converted)} products to {csv_path}")


def main():
    """Run all examples"""
    print("\n" + "="*60)
    print("PRICE SCRAPER - USAGE EXAMPLES")
    print("="*60)
    
    try:
        # Uncomment examples you want to run
        
        example_1_basic_scraping()
        # example_2_currency_conversion()
        # example_3_save_and_display()
        # example_4_create_charts()
        # example_5_available_currencies()
        # example_6_batch_conversion()
        
        print("\n" + "="*60)
        print("Examples completed successfully!")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\nError running examples: {e}")


if __name__ == "__main__":
    main()
