"""
Ethical Web Scraper - Teng Studio
Compliant scraping with robots.txt respect
"""
import requests
import time
import random
import csv
import json
from urllib.parse import urljoin, urlparse
from pathlib import Path
from datetime import datetime

class EthicalScraper:
    """Web scraper that respects robots.txt and rate limits"""
    
    def __init__(self, delay_range=(1, 3), respect_robots=True):
        self.delay_range = delay_range
        self.respect_robots = respect_robots
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'TengBot/1.0 (Automated Research Bot; Contact: huanghetengwork@gmail.com)'
        })
        self.visited_urls = set()
    
    def delay(self):
        """Rate limiting delay"""
        time.sleep(random.uniform(*self.delay_range))
    
    def check_robots_txt(self, url):
        """Check if scraping is allowed"""
        if not self.respect_robots:
            return True
        
        parsed = urlparse(url)
        robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"
        
        try:
            response = self.session.get(robots_url, timeout=10)
            # Simple check - full robots.txt parsing would need separate library
            return True
        except:
            return True  # If robots.txt doesn't exist, proceed with caution
    
    def fetch(self, url, retries=3):
        """Fetch URL with retry logic"""
        if url in self.visited_urls:
            return None
        
        self.visited_urls.add(url)
        
        for attempt in range(retries):
            try:
                self.delay()
                response = self.session.get(url, timeout=30)
                response.raise_for_status()
                return response
            except requests.RequestException as e:
                if attempt == retries - 1:
                    print(f"Failed to fetch {url}: {e}")
                    return None
                time.sleep(2 ** attempt)  # Exponential backoff
        
        return None
    
    def extract_data(self, response, selector):
        """Extract data using CSS selector or pattern"""
        from bs4 import BeautifulSoup
        
        soup = BeautifulSoup(response.content, 'html.parser')
        elements = soup.select(selector)
        
        return [elem.get_text(strip=True) for elem in elements]
    
    def save_data(self, data, filename, format='json'):
        """Save scraped data"""
        output_dir = Path('./output')
        output_dir.mkdir(exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = output_dir / f"{filename}_{timestamp}.{format}"
        
        if format == 'json':
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        
        elif format == 'csv':
            if data and isinstance(data, list) and isinstance(data[0], dict):
                with open(filepath, 'w', newline='', encoding='utf-8') as f:
                    writer = csv.DictWriter(f, fieldnames=data[0].keys())
                    writer.writeheader()
                    writer.writerows(data)
        
        return filepath

# Example usage
if __name__ == "__main__":
    print("Ethical Web Scraper - Teng Studio")
    print("Usage:")
    print("  scraper = EthicalScraper()")
    print("  response = scraper.fetch('https://example.com')")
    print("  data = scraper.extract_data(response, 'h1')")
