"""
Main Application
Price Scraper and Currency Converter
"""

import sys
import logging
from scraper import PriceScraper
from converter import CurrencyConverter
from utils import DataHandler, TableFormatter, ChartGenerator

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class PriceScraperApp:
    """Main application class"""
    
    def __init__(self):
        """Initialize the application"""
        self.scraper = PriceScraper()
        self.converter = CurrencyConverter()
        self.data_handler = DataHandler()
        self.products = []
        self.converted_products = []
    
    def display_menu(self):
        """Display main menu"""
        print("\n" + "="*50)
        print("PRICE SCRAPER & CURRENCY CONVERTER")
        print("="*50)
        print("1. Scrape books.toscrape.com")
        print("2. Get available currencies")
        print("3. Convert prices to another currency")
        print("4. Display products in table")
        print("5. Save products to CSV")
        print("6. Save products to JSON")
        print("7. Generate price comparison chart")
        print("8. Generate price distribution chart")
        print("9. Run complete workflow (scrape + convert)")
        print("0. Exit")
        print("="*50)
    
    def run_complete_workflow(self):
        """Run complete workflow: scrape and convert"""
        try:
            # Scrape
            print("\n[1/3] Scraping products...")
            self.products = self.scraper.scrape_books_toscrape()
            print(f"✓ Scraped {len(self.products)} products\n")
            
            # Get currency choice
            print("[2/3] Currency Conversion")
            print("Available currencies: USD, GBP, EUR, KES, JPY, INR, AUD, CAD...")
            target_currency = input("Enter target currency code (e.g., KES): ").strip().upper()
            
            # Convert
            print(f"\nConverting to {target_currency}...")
            self.converted_products = self.converter.convert_products(
                self.products, target_currency
            )
            print(f"✓ Converted {len(self.converted_products)} products\n")
            
            # Display
            print("[3/3] Display Results")
            if self.converted_products:
                table = TableFormatter.display_products(self.converted_products)
                print(table)
                TableFormatter.print_summary(self.converted_products)
                
                # Save
                save_choice = input("Save products? (csv/json/both/no): ").strip().lower()
                if save_choice in ['csv', 'both']:
                    csv_path = self.data_handler.save_to_csv(self.converted_products)
                    print(f"✓ Saved to CSV: {csv_path}")
                if save_choice in ['json', 'both']:
                    json_path = self.data_handler.save_to_json(self.converted_products)
                    print(f"✓ Saved to JSON: {json_path}")
                
                # Chart
                chart_choice = input("Generate chart? (yes/no): ").strip().lower()
                if chart_choice == 'yes':
                    chart_path = f"output/price_comparison_{target_currency}.png"
                    ChartGenerator.plot_price_comparison(
                        self.converted_products,
                        f"Price Comparison (GBP → {target_currency})",
                        chart_path
                    )
                    print(f"✓ Chart saved to: {chart_path}")
            else:
                print("No products to display")
        
        except Exception as e:
            logger.error(f"Error in workflow: {e}")
            print(f"Error: {e}")
    
    def scrape_books(self):
        """Scrape books.toscrape.com"""
        try:
            print("\nScraping books.toscrape.com...")
            self.products = self.scraper.scrape_books_toscrape()
            print(f"✓ Successfully scraped {len(self.products)} products")
            print("\nPreview:")
            for i, product in enumerate(self.products[:3], 1):
                print(f"{i}. {product['name']}: £{product['price']}")
        except Exception as e:
            logger.error(f"Error scraping: {e}")
            print(f"Error: {e}")
    
    def show_currencies(self):
        """Show available currencies"""
        try:
            print("\nFetching available currencies...")
            currencies = self.converter.get_available_currencies()
            if currencies:
                print(f"\nFound {len(currencies)} currencies:")
                print(", ".join(currencies[:20]))
                if len(currencies) > 20:
                    print(f"... and {len(currencies) - 20} more")
            else:
                print("Could not fetch currencies")
        except Exception as e:
            logger.error(f"Error fetching currencies: {e}")
            print(f"Error: {e}")
    
    def convert_prices(self):
        """Convert prices to another currency"""
        if not self.products:
            print("Error: No products scraped yet. Please scrape first (option 1)")
            return
        
        try:
            target_currency = input("Enter target currency code (e.g., KES, USD, EUR): ").strip().upper()
            print(f"\nConverting {len(self.products)} products to {target_currency}...")
            
            self.converted_products = self.converter.convert_products(
                self.products, target_currency
            )
            print(f"✓ Successfully converted {len(self.converted_products)} products")
        except Exception as e:
            logger.error(f"Error converting prices: {e}")
            print(f"Error: {e}")
    
    def display_table(self):
        """Display products in table format"""
        if not self.converted_products and not self.products:
            print("Error: No products available. Please scrape first.")
            return
        
        products = self.converted_products if self.converted_products else self.products
        table = TableFormatter.display_products(products)
        print("\n" + table)
        TableFormatter.print_summary(products)
    
    def save_csv(self):
        """Save products to CSV"""
        if not self.converted_products and not self.products:
            print("Error: No products to save")
            return
        
        products = self.converted_products if self.converted_products else self.products
        try:
            filepath = self.data_handler.save_to_csv(products)
            print(f"✓ Saved to: {filepath}")
        except Exception as e:
            print(f"Error: {e}")
    
    def save_json(self):
        """Save products to JSON"""
        if not self.converted_products and not self.products:
            print("Error: No products to save")
            return
        
        products = self.converted_products if self.converted_products else self.products
        try:
            filepath = self.data_handler.save_to_json(products)
            print(f"✓ Saved to: {filepath}")
        except Exception as e:
            print(f"Error: {e}")
    
    def generate_comparison_chart(self):
        """Generate price comparison chart"""
        if not self.converted_products:
            print("Error: No converted products available")
            return
        
        try:
            chart_path = f"output/price_comparison.png"
            ChartGenerator.plot_price_comparison(self.converted_products, save_path=chart_path)
            print(f"✓ Chart saved to: {chart_path}")
        except Exception as e:
            print(f"Error: {e}")
    
    def generate_distribution_chart(self):
        """Generate price distribution chart"""
        if not self.converted_products and not self.products:
            print("Error: No products available")
            return
        
        products = self.converted_products if self.converted_products else self.products
        try:
            chart_path = f"output/price_distribution.png"
            ChartGenerator.plot_price_distribution(products, save_path=chart_path)
            print(f"✓ Chart saved to: {chart_path}")
        except Exception as e:
            print(f"Error: {e}")
    
    def run(self):
        """Run the main application loop"""
        print("\nWelcome to Price Scraper & Currency Converter!")
        
        while True:
            self.display_menu()
            choice = input("Enter your choice: ").strip()
            
            if choice == '1':
                self.scrape_books()
            elif choice == '2':
                self.show_currencies()
            elif choice == '3':
                self.convert_prices()
            elif choice == '4':
                self.display_table()
            elif choice == '5':
                self.save_csv()
            elif choice == '6':
                self.save_json()
            elif choice == '7':
                self.generate_comparison_chart()
            elif choice == '8':
                self.generate_distribution_chart()
            elif choice == '9':
                self.run_complete_workflow()
            elif choice == '0':
                print("\nThank you for using Price Scraper & Currency Converter!")
                sys.exit(0)
            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    app = PriceScraperApp()
    app.run()
