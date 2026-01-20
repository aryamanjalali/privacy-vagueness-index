"""
Privacy Policy Scraper
Scrapes privacy policy text from major tech companies
"""

import requests
from bs4 import BeautifulSoup
import os
import time
import json
from typing import Dict, Optional

class PrivacyPolicyScraper:
    """Scraper for collecting privacy policy text from tech companies"""
    
    def __init__(self):
        # Get script directory to ensure paths work from any location
        script_dir = os.path.dirname(os.path.abspath(__file__))
        self.base_dir = os.path.join(script_dir, "data", "policies")
        self.fallback_dir = os.path.join(script_dir, "data", "fallback")
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        # Dictionary of company names and their privacy policy URLs
        self.companies = {
            'Google': 'https://policies.google.com/privacy',
            'Facebook': 'https://www.facebook.com/privacy/policy',
            'Amazon': 'https://www.amazon.com/gp/help/customer/display.html?nodeId=GX7NJQ4ZB8MHFRNJ',
            'Twitter': 'https://twitter.com/en/privacy',
            'Microsoft': 'https://privacy.microsoft.com/en-us/privacystatement',
            'Apple': 'https://www.apple.com/privacy/privacy-policy/',
            'Netflix': 'https://help.netflix.com/legal/privacy',
            'LinkedIn': 'https://www.linkedin.com/legal/privacy-policy',
            'Instagram': 'https://privacycenter.instagram.com/policy',
            'YouTube': 'https://www.youtube.com/static?template=privacy_guidelines',
            'TikTok': 'https://www.tiktok.com/legal/privacy-policy',
            'Snapchat': 'https://www.snap.com/en-US/privacy/privacy-policy',
            'Uber': 'https://www.uber.com/legal/en/document/?name=privacy-notice',
            'Airbnb': 'https://www.airbnb.com/help/article/2855/privacy-policy',
            'Spotify': 'https://www.spotify.com/us/legal/privacy-policy/'
        }
    
    def fetch_policy(self, url: str, timeout: int = 10) -> Optional[str]:
        """
        Fetch privacy policy text from a URL
        
        Args:
            url: URL of the privacy policy
            timeout: Request timeout in seconds
            
        Returns:
            Extracted text or None if failed
        """
        try:
            response = requests.get(url, headers=self.headers, timeout=timeout)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove non-content HTML elements
            for script in soup(["script", "style", "nav", "header", "footer"]):
                script.decompose()
            
            # Extract main content area (prioritize semantic HTML elements)
            main_content = soup.find('main') or soup.find('article') or soup.find('div', class_='content')
            
            if main_content:
                text = main_content.get_text(separator=' ', strip=True)
            else:
                # Fallback: extract all text if no main content area found
                text = soup.get_text(separator=' ', strip=True)
            
            # Normalize whitespace and clean up text
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = ' '.join(chunk for chunk in chunks if chunk)
            
            # Return text only if it meets minimum length requirement
            return text if len(text) > 500 else None
            
        except Exception as e:
            print(f"Error fetching {url}: {str(e)}")
            return None
    
    def check_fallback(self, company: str) -> Optional[str]:
        """
        Check if a fallback text file exists for a company
        
        Args:
            company: Company name
            
        Returns:
            Text content if file exists, None otherwise
        """
        fallback_file = os.path.join(self.fallback_dir, f"{company.lower().replace(' ', '_')}.txt")
        if os.path.exists(fallback_file):
            try:
                with open(fallback_file, 'r', encoding='utf-8') as f:
                    return f.read()
            except Exception as e:
                print(f"Error reading fallback file for {company}: {str(e)}")
        return None
    
    def scrape_all(self, use_fallback: bool = True) -> Dict[str, str]:
        """
        Scrape privacy policies from all companies
        
        Args:
            use_fallback: Whether to use fallback files if scraping fails
            
        Returns:
            Dictionary mapping company names to policy text
        """
        os.makedirs(self.base_dir, exist_ok=True)
        os.makedirs(self.fallback_dir, exist_ok=True)
        
        results = {}
        successful = 0
        failed = []
        
        print("=" * 60)
        print("Privacy Policy Scraper")
        print("=" * 60)
        
        for company, url in self.companies.items():
            print(f"\nScraping {company}...")
            print(f"URL: {url}")
            
            # Try to fetch from URL
            text = self.fetch_policy(url)
            
            # If failed and fallback enabled, try fallback
            if not text and use_fallback:
                print(f"  Scraping failed, checking fallback...")
                text = self.check_fallback(company)
            
            if text:
                filename = os.path.join(self.base_dir, f"{company.lower().replace(' ', '_')}.txt")
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(text)
                
                results[company] = text
                successful += 1
                print(f"  Successfully saved {len(text)} characters")
            else:
                failed.append(company)
                print(f"  Failed to fetch policy")
            
            # Wait between requests to avoid overloading servers
            time.sleep(1)
        
        print("\n" + "=" * 60)
        print(f"Scraping Summary:")
        print(f"  Successful: {successful}/{len(self.companies)}")
        if failed:
            print(f"  Failed: {', '.join(failed)}")
            print(f"\n  Note: For failed companies, you can manually copy")
            print(f"  their privacy policy text to:")
            print(f"  {self.fallback_dir}/<company_name>.txt")
        print("=" * 60)
        
        return results
    
    def save_metadata(self, results: Dict[str, str]):
        """Save metadata about scraped policies"""
        metadata = {
            'total_companies': len(self.companies),
            'successful_scrapes': len(results),
            'companies': list(results.keys()),
            'text_lengths': {company: len(text) for company, text in results.items()}
        }
        
        metadata_file = os.path.join(self.base_dir, 'metadata.json')
        with open(metadata_file, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2)
        
        print(f"\nMetadata saved to {metadata_file}")


if __name__ == "__main__":
    scraper = PrivacyPolicyScraper()
    results = scraper.scrape_all(use_fallback=True)
    scraper.save_metadata(results)
    
    print(f"\nTotal policies collected: {len(results)}")
    print(f"Files saved to: data/policies/")

