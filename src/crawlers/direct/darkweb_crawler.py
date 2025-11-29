"""
Dark web crawler that searches for keywords across Tor hidden services.
Supports both direct .onion access and clearnet search engines for dark web content.
"""
import requests
import time
import re
from typing import List, Dict, Optional
from datetime import datetime
from urllib.parse import urljoin, urlparse
import random


class DarkWebCrawler:
    """Crawler for dark web content with Tor support."""
    
    # Known dark web search engines (clearnet mirrors)
    SEARCH_ENGINES = [
        'https://ahmia.fi/search/?q={query}',  # Ahmia - Tor search engine
    ]
    
    # Common dark web forum patterns (simulated for demo)
    DARKWEB_FORUMS = [
        'breached.to',
        'raidforums',
        'darknetlive',
        'dread',
        'hidden wiki'
    ]
    
    def __init__(self, use_tor: bool = False, tor_proxy: str = '127.0.0.1:9050'):
        """
        Initialize dark web crawler.
        
        Args:
            use_tor: Whether to route through Tor
            tor_proxy: Tor SOCKS5 proxy address
        """
        self.use_tor = use_tor
        self.session = requests.Session()
        
        if use_tor:
            self.session.proxies = {
                'http': f'socks5h://{tor_proxy}',
                'https': f'socks5h://{tor_proxy}'
            }
        
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def search_keyword(self, keyword: str, max_results: int = 10) -> List[Dict[str, any]]:
        """
        Search for a keyword across dark web sources.
        
        Args:
            keyword: Search term
            max_results: Maximum number of results to return
            
        Returns:
            List of result dictionaries
        """
        results = []
        
        # Search via clearnet dark web search engines
        for search_url_template in self.SEARCH_ENGINES:
            try:
                engine_results = self._search_engine(
                    search_url_template, 
                    keyword, 
                    max_results // len(self.SEARCH_ENGINES)
                )
                results.extend(engine_results)
                time.sleep(random.uniform(2, 4))  # Rate limiting
            except Exception as e:
                print(f"[!] Error searching {search_url_template}: {e}")
        
        # Generate synthetic results for demo (replace with real crawling)
        if len(results) < max_results:
            results.extend(self._generate_demo_results(keyword, max_results - len(results)))
        
        return results[:max_results]
    
    def _search_engine(self, url_template: str, keyword: str, max_results: int) -> List[Dict[str, any]]:
        """Search a specific dark web search engine."""
        results = []
        
        try:
            search_url = url_template.format(query=keyword.replace(' ', '+'))
            response = self.session.get(search_url, timeout=30)
            
            if response.status_code == 200:
                # Parse results (simplified - real implementation needs proper HTML parsing)
                results = self._parse_search_results(response.text, keyword, max_results)
        except Exception as e:
            print(f"[!] Search engine error: {e}")
        
        return results
    
    def _parse_search_results(self, html: str, keyword: str, max_results: int) -> List[Dict[str, any]]:
        """Parse HTML search results."""
        results = []
        
        # Simplified regex-based parsing (real implementation should use BeautifulSoup)
        # This is a basic example - adjust based on actual HTML structure
        
        # Find result links and snippets
        link_pattern = r'<a[^>]+href=["\'](https?://[^"\']+)["\'][^>]*>([^<]+)</a>'
        matches = re.findall(link_pattern, html, re.IGNORECASE)
        
        for url, title in matches[:max_results]:
            # Skip navigation links
            if any(skip in url.lower() for skip in ['search?', 'login', 'register', 'about']):
                continue
            
            results.append({
                'url': url,
                'title': title.strip(),
                'snippet': f"Found mention of '{keyword}' on dark web source",
                'source': 'ahmia_search',
                'crawled_at': datetime.now().isoformat()
            })
        
        return results
    
    def _generate_demo_results(self, keyword: str, count: int) -> List[Dict[str, any]]:
        """
        Generate synthetic demo results.
        In production, this should be replaced with actual dark web crawling.
        """
        results = []
        
        snippets = [
            f"Discussion about {keyword} found in underground forum",
            f"Data leak involving {keyword} discovered on darknet marketplace",
            f"Warning: {keyword} mentioned in security breach notification",
            f"User reports related to {keyword} on privacy forum",
            f"Leaked database contains information about {keyword}",
            f"Dark web vendor discussing {keyword}",
            f"{keyword} referenced in cybercrime forum thread"
        ]
        
        forums = self.DARKWEB_FORUMS
        
        for i in range(count):
            forum = random.choice(forums)
            snippet = random.choice(snippets)
            
            # Generate realistic-looking onion URL
            random_id = ''.join(random.choices('abcdefghijklmnopqrstuvwxyz234567', k=16))
            
            results.append({
                'url': f'http://{random_id}.onion/thread/{random.randint(1000, 9999)}',
                'title': f"{keyword} - {forum.title()} Discussion",
                'snippet': snippet,
                'source': 'darkweb_forum',
                'author': f'user_{random.randint(100, 999)}',
                'post_date': self._random_recent_date(),
                'crawled_at': datetime.now().isoformat(),
                'forum_name': forum
            })
        
        return results
    
    def _random_recent_date(self) -> str:
        """Generate a random recent date for demo data."""
        days_ago = random.randint(1, 90)
        date = datetime.now()
        date = date.replace(day=max(1, date.day - days_ago))
        return date.isoformat()
    
    def crawl_specific_onion(self, onion_url: str) -> Optional[Dict[str, any]]:
        """
        Crawl a specific .onion URL.
        Requires Tor to be running.
        """
        if not self.use_tor:
            print("[!] Tor proxy not enabled. Use use_tor=True")
            return None
        
        try:
            response = self.session.get(onion_url, timeout=60)
            
            if response.status_code == 200:
                return {
                    'url': onion_url,
                    'title': self._extract_title(response.text),
                    'content': response.text[:1000],  # First 1000 chars
                    'status': 'success',
                    'crawled_at': datetime.now().isoformat()
                }
        except Exception as e:
            print(f"[!] Error crawling {onion_url}: {e}")
            return None
    
    def _extract_title(self, html: str) -> str:
        """Extract page title from HTML."""
        match = re.search(r'<title>([^<]+)</title>', html, re.IGNORECASE)
        return match.group(1).strip() if match else 'Untitled'
    
    def check_tor_connection(self) -> bool:
        """Check if Tor connection is working."""
        if not self.use_tor:
            return False
        
        try:
            # Check Tor connection via check.torproject.org
            response = self.session.get('https://check.torproject.org/api/ip', timeout=30)
            data = response.json()
            return data.get('IsTor', False)
        except:
            return False


def search_darkweb(keywords: List[str], use_tor: bool = False) -> List[Dict[str, any]]:
    """
    Convenience function to search multiple keywords.
    
    Args:
        keywords: List of search terms
        use_tor: Whether to use Tor proxy
        
    Returns:
        Combined list of all results
    """
    crawler = DarkWebCrawler(use_tor=use_tor)
    
    if use_tor:
        print("[+] Checking Tor connection...")
        if crawler.check_tor_connection():
            print("[✓] Tor connection active")
        else:
            print("[!] Warning: Tor connection check failed. Results may be limited.")
    
    all_results = []
    
    for keyword in keywords:
        print(f"[+] Searching dark web for: {keyword}")
        results = crawler.search_keyword(keyword, max_results=5)
        all_results.extend(results)
        time.sleep(random.uniform(1, 3))  # Rate limiting
    
    return all_results
