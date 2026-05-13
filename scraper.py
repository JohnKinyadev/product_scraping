"""
Price Scraper Module
Scrapes product prices from e-commerce websites
"""

import requests
from bs4 import BeautifulSoup
import logging
from typing import List, Dict
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class PriceScraper:
    """Scrapes product prices from websites"""
    
    def __init__(self, timeout: int = 10):
        """
        Initialize the scraper
        
        Args:
            timeout: Request timeout in seconds
        """
        self.timeout = timeout
        self.products = []
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def scrape_books_toscrape(self) -> List[Dict]:
        """
        Scrape books from books.toscrape.com
        
        Returns:
            List of dictionaries with product name and price
        """
        try:
            logger.info("Starting to scrape books.toscrape.com...")
            url = "https://books.toscrape.com/"
            
            response = requests.get(url, headers=self.headers, timeout=self.timeout)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            products = soup.find_all('article', class_='product_pod')
            
            scraped_products = []
            for product in products[:10]:  # Get first 10 products
                try:
                    name = product.h2.a.get('title', 'N/A')
                    price_text = product.find('p', class_='price_color').text
                    # Extract price value (remove currency symbol and convert)
                    price = float(price_text.replace('£', '').strip())
                    
                    scraped_products.append({
                        'name': name,
                        'price': price,
                        'currency': 'GBP',
                        'source': 'books.toscrape.com',
                        'timestamp': datetime.now().isoformat()
                    })
                    logger.info(f"Scraped: {name} - £{price}")
                except Exception as e:
                    logger.warning(f"Error parsing product: {e}")
                    continue
            
            logger.info(f"Successfully scraped {len(scraped_products)} products")
            self.products = scraped_products
            return scraped_products
            
        except requests.exceptions.ConnectionError as e:
            logger.error(f"Connection error: {e}")
            raise
        except requests.exceptions.Timeout as e:
            logger.error(f"Request timeout: {e}")
            raise
        except Exception as e:
            logger.error(f"Error scraping website: {e}")
            raise
    
    def scrape_jumia_kenya(self) -> List[Dict]:
        """
        Scrape products from Jumia Kenya
        Note: Jumia has anti-scraping measures, use with caution
        
        Returns:
            List of dictionaries with product name and price
        """
        try:
            logger.info("Starting to scrape Jumia Kenya...")
            url = "https://www.jumia.co.ke/electronics"
            
            response = requests.get(url, headers=self.headers, timeout=self.timeout)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            # Jumia structure may vary, adjust selectors as needed
            products = soup.find_all('article', class_='prd')
            
            scraped_products = []
            for product in products[:10]:
                try:
                    name_elem = product.find('h2', class_='prd-name')
                    price_elem = product.find('div', class_='prc')
                    
                    if name_elem and price_elem:
                        name = name_elem.text.strip()
                        price_text = price_elem.text.strip()
                        # Extract numeric price
                        price = float(''.join(filter(lambda x: x.isdigit() or x == '.', price_text)))
                        
                        scraped_products.append({
                            'name': name,
                            'price': price,
                            'currency': 'KES',
                            'source': 'jumia.co.ke',
                            'timestamp': datetime.now().isoformat()
                        })
                        logger.info(f"Scraped: {name} - KES {price}")
                except Exception as e:
                    logger.warning(f"Error parsing product: {e}")
                    continue
            
            logger.info(f"Successfully scraped {len(scraped_products)} products")
            self.products = scraped_products
            return scraped_products
            
        except requests.exceptions.ConnectionError as e:
            logger.error(f"Connection error: {e}")
            raise
        except requests.exceptions.Timeout as e:
            logger.error(f"Request timeout: {e}")
            raise
        except Exception as e:
            logger.error(f"Error scraping Jumia: {e}")
            raise
    
    def get_products(self) -> List[Dict]:
        """Get all scraped products"""
        return self.products
    
    def clear_products(self):
        """Clear all scraped products"""
        self.products = []
