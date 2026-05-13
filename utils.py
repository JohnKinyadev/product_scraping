"""
Utilities Module
Handles data saving, loading, and visualization
"""

import json
import csv
import logging
import os
from typing import List, Dict
from datetime import datetime
import pandas as pd
from tabulate import tabulate

try:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
except ImportError:
    plt = None

logger = logging.getLogger(__name__)


class DataHandler:
    """Handles data saving and loading"""
    
    def __init__(self, output_dir: str = "output"):
        """
        Initialize data handler
        
        Args:
            output_dir: Directory to save output files
        """
        self.output_dir = output_dir
        self._create_output_dir()
    
    def _create_output_dir(self):
        """Create output directory if it doesn't exist"""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
            logger.info(f"Created output directory: {self.output_dir}")
    
    def save_to_csv(self, products: List[Dict], filename: str = None) -> str:
        """
        Save products to CSV file
        
        Args:
            products: List of product dictionaries
            filename: Output filename (auto-generated if not provided)
        
        Returns:
            Path to saved file
        """
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"products_{timestamp}.csv"
        
        filepath = os.path.join(self.output_dir, filename)
        
        try:
            df = pd.DataFrame(products)
            df.to_csv(filepath, index=False)
            logger.info(f"Saved {len(products)} products to {filepath}")
            return filepath
        except Exception as e:
            logger.error(f"Error saving to CSV: {e}")
            raise
    
    def save_to_json(self, products: List[Dict], filename: str = None) -> str:
        """
        Save products to JSON file
        
        Args:
            products: List of product dictionaries
            filename: Output filename (auto-generated if not provided)
        
        Returns:
            Path to saved file
        """
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"products_{timestamp}.json"
        
        filepath = os.path.join(self.output_dir, filename)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(products, f, indent=2, ensure_ascii=False)
            logger.info(f"Saved {len(products)} products to {filepath}")
            return filepath
        except Exception as e:
            logger.error(f"Error saving to JSON: {e}")
            raise
    
    def load_from_csv(self, filepath: str) -> List[Dict]:
        """
        Load products from CSV file
        
        Args:
            filepath: Path to CSV file
        
        Returns:
            List of product dictionaries
        """
        try:
            df = pd.read_csv(filepath)
            products = df.to_dict('records')
            logger.info(f"Loaded {len(products)} products from {filepath}")
            return products
        except Exception as e:
            logger.error(f"Error loading from CSV: {e}")
            raise
    
    def load_from_json(self, filepath: str) -> List[Dict]:
        """
        Load products from JSON file
        
        Args:
            filepath: Path to JSON file
        
        Returns:
            List of product dictionaries
        """
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                products = json.load(f)
            logger.info(f"Loaded {len(products)} products from {filepath}")
            return products
        except Exception as e:
            logger.error(f"Error loading from JSON: {e}")
            raise


class TableFormatter:
    """Formats and displays data in tables"""
    
    @staticmethod
    def display_products(products: List[Dict], max_rows: int = None) -> str:
        """
        Display products in a readable table format
        
        Args:
            products: List of product dictionaries
            max_rows: Maximum rows to display (None for all)
        
        Returns:
            Formatted table string
        """
        if not products:
            return "No products to display"
        
        # Prepare data for display
        display_products = products[:max_rows] if max_rows else products
        
        # Create table with selected columns
        columns = ['name', 'original_price', 'original_currency', 'price', 'currency']
        
        # Filter to only existing columns
        available_cols = [col for col in columns if any(col in str(p) for p in display_products)]
        if not available_cols:
            available_cols = list(display_products[0].keys())[:5]
        
        table_data = []
        for product in display_products:
            row = [product.get(col, 'N/A') for col in available_cols]
            table_data.append(row)
        
        table_str = tabulate(table_data, headers=available_cols, tablefmt='grid')
        return table_str
    
    @staticmethod
    def print_summary(products: List[Dict]):
        """
        Print summary statistics of products
        
        Args:
            products: List of product dictionaries
        """
        if not products:
            print("No products to summarize")
            return
        
        df = pd.DataFrame(products)
        print("\n=== SUMMARY ===")
        print(f"Total Products: {len(products)}")
        
        if 'price' in df.columns:
            print(f"Average Price: {df['price'].mean():.2f}")
            print(f"Min Price: {df['price'].min():.2f}")
            print(f"Max Price: {df['price'].max():.2f}")
        
        if 'currency' in df.columns:
            print(f"Target Currency: {df['currency'].iloc[0] if len(df) > 0 else 'N/A'}")
        
        print()


class ChartGenerator:
    """Generates visualization charts"""
    
    @staticmethod
    def plot_price_comparison(products: List[Dict], title: str = "Price Comparison",
                             save_path: str = None) -> None:
        """
        Plot original vs converted prices
        
        Args:
            products: List of product dictionaries with original_price and price
            title: Chart title
            save_path: Path to save chart (if provided)
        """
        if not plt:
            logger.warning("matplotlib not available, skipping chart generation")
            return
        
        if not products or 'original_price' not in products[0]:
            logger.warning("No original price data available for comparison")
            return
        
        try:
            df = pd.DataFrame(products)
            
            # Prepare data
            names = [name[:20] + "..." if len(name) > 20 else name 
                    for name in df['name'].tolist()]
            original_prices = df['original_price'].tolist()
            converted_prices = df['price'].tolist()
            
            # Create figure
            fig, ax = plt.subplots(figsize=(12, 6))
            
            x = range(len(names))
            width = 0.35
            
            bars1 = ax.bar([i - width/2 for i in x], original_prices, width, 
                          label='Original Price', alpha=0.8)
            bars2 = ax.bar([i + width/2 for i in x], converted_prices, width,
                          label='Converted Price', alpha=0.8)
            
            ax.set_xlabel('Products')
            ax.set_ylabel('Price')
            ax.set_title(title)
            ax.set_xticks(x)
            ax.set_xticklabels(names, rotation=45, ha='right')
            ax.legend()
            
            plt.tight_layout()
            
            if save_path:
                plt.savefig(save_path, dpi=300, bbox_inches='tight')
                logger.info(f"Chart saved to {save_path}")
            else:
                plt.show()
            
            plt.close()
            
        except Exception as e:
            logger.error(f"Error generating chart: {e}")
    
    @staticmethod
    def plot_price_distribution(products: List[Dict], 
                               save_path: str = None) -> None:
        """
        Plot distribution of converted prices
        
        Args:
            products: List of product dictionaries
            save_path: Path to save chart
        """
        if not plt:
            logger.warning("matplotlib not available, skipping chart generation")
            return
        
        if not products or 'price' not in products[0]:
            logger.warning("No price data available")
            return
        
        try:
            df = pd.DataFrame(products)
            prices = df['price'].tolist()
            
            fig, ax = plt.subplots(figsize=(10, 6))
            ax.hist(prices, bins=10, edgecolor='black', alpha=0.7)
            ax.set_xlabel('Price')
            ax.set_ylabel('Frequency')
            ax.set_title('Price Distribution')
            
            plt.tight_layout()
            
            if save_path:
                plt.savefig(save_path, dpi=300, bbox_inches='tight')
                logger.info(f"Chart saved to {save_path}")
            else:
                plt.show()
            
            plt.close()
            
        except Exception as e:
            logger.error(f"Error generating chart: {e}")
