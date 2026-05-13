"""
Currency Converter Module
Converts prices between different currencies using free APIs
"""

import requests
import logging
from typing import Dict, List, Optional
from functools import lru_cache

logger = logging.getLogger(__name__)


class CurrencyConverter:
    """Converts currency using free APIs"""
    
    # Free currency conversion APIs
    EXCHANGERATE_API = "https://api.exchangerate-api.com/v4/latest"
    FIXER_API = "https://api.exchangerate.host/latest"
    
    def __init__(self, api_choice: str = "exchangerate"):
        """
        Initialize currency converter
        
        Args:
            api_choice: 'exchangerate' or 'fixer' for different APIs
        """
        self.api_choice = api_choice
        self.cache = {}
        self.timeout = 10
    
    @lru_cache(maxsize=128)
    def get_exchange_rate(self, from_currency: str, to_currency: str) -> Optional[float]:
        """
        Get exchange rate between two currencies
        
        Args:
            from_currency: Source currency code (e.g., 'USD')
            to_currency: Target currency code (e.g., 'KES')
        
        Returns:
            Exchange rate or None if error
        """
        if from_currency == to_currency:
            return 1.0
        
        try:
            if self.api_choice == "exchangerate":
                url = f"{self.EXCHANGERATE_API}/{from_currency.upper()}"
            else:
                url = f"{self.FIXER_API}?base={from_currency.upper()}"
            
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
            
            data = response.json()
            
            if self.api_choice == "exchangerate":
                rate = data['rates'].get(to_currency.upper())
            else:
                rate = data['rates'].get(to_currency.upper())
            
            if rate:
                logger.info(f"Exchange rate {from_currency} to {to_currency}: {rate}")
                return rate
            else:
                logger.warning(f"Currency {to_currency} not found")
                return None
                
        except requests.exceptions.ConnectionError as e:
            logger.error(f"Connection error fetching exchange rate: {e}")
            return None
        except requests.exceptions.Timeout as e:
            logger.error(f"Timeout fetching exchange rate: {e}")
            return None
        except Exception as e:
            logger.error(f"Error fetching exchange rate: {e}")
            return None
    
    def convert_price(self, amount: float, from_currency: str, 
                     to_currency: str) -> Optional[float]:
        """
        Convert a price from one currency to another
        
        Args:
            amount: Amount to convert
            from_currency: Source currency code
            to_currency: Target currency code
        
        Returns:
            Converted amount or None if error
        """
        rate = self.get_exchange_rate(from_currency, to_currency)
        if rate is None:
            logger.warning(f"Could not convert {amount} {from_currency} to {to_currency}")
            return None
        
        converted = amount * rate
        logger.info(f"{amount} {from_currency} = {converted:.2f} {to_currency}")
        return round(converted, 2)
    
    def convert_products(self, products: List[Dict], to_currency: str) -> List[Dict]:
        """
        Convert all product prices to target currency
        
        Args:
            products: List of product dictionaries with 'price' and 'currency' keys
            to_currency: Target currency code
        
        Returns:
            List of products with converted prices
        """
        converted_products = []
        
        for product in products:
            try:
                converted_price = self.convert_price(
                    product['price'],
                    product.get('currency', 'USD'),
                    to_currency
                )
                
                if converted_price is not None:
                    converted_product = product.copy()
                    converted_product['original_price'] = product['price']
                    converted_product['original_currency'] = product.get('currency', 'USD')
                    converted_product['price'] = converted_price
                    converted_product['currency'] = to_currency
                    converted_products.append(converted_product)
                else:
                    logger.warning(f"Skipping product: {product.get('name', 'Unknown')}")
            except Exception as e:
                logger.error(f"Error converting product: {e}")
                continue
        
        return converted_products
    
    def get_available_currencies(self) -> List[str]:
        """
        Get list of available currencies
        
        Returns:
            List of currency codes
        """
        try:
            if self.api_choice == "exchangerate":
                url = f"{self.EXCHANGERATE_API}/USD"
            else:
                url = f"{self.FIXER_API}?base=USD"
            
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
            
            data = response.json()
            currencies = sorted(data['rates'].keys())
            logger.info(f"Found {len(currencies)} available currencies")
            return currencies
            
        except Exception as e:
            logger.error(f"Error fetching available currencies: {e}")
            return []
    
    def clear_cache(self):
        """Clear the exchange rate cache"""
        self.get_exchange_rate.cache_clear()
        self.cache.clear()
        logger.info("Cache cleared")
