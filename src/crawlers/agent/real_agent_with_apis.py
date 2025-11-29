"""
REAL Agentic AI Integration - Uses actual AI APIs and services.

This module demonstrates how to integrate real agentic AI tools:
1. SerpAPI - For real Google/social media searches
2. OpenAI - For intelligent content analysis
3. Browser automation - For JavaScript sites

SETUP REQUIRED:
- pip install openai serpapi googlesearch-python beautifulsoup4
- Set environment variables: OPENAI_API_KEY, SERPAPI_KEY
"""
import os
import json
import time
from typing import List, Dict, Optional
from datetime import datetime
import requests


# ============================================================================
# OPTION 1: SerpAPI Integration (Real Google Search)
# ============================================================================
class SerpAPIAgent:
    """
    Real Google search using SerpAPI.
    Get API key: https://serpapi.com/
    """
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('SERPAPI_KEY')
        if not self.api_key:
            print("[!] Warning: SERPAPI_KEY not set. Using mock mode.")
            self.mock_mode = True
        else:
            self.mock_mode = False
    
    def search(self, keyword: str, num_results: int = 10) -> List[Dict]:
        """Search Google using SerpAPI."""
        if self.mock_mode:
            return self._mock_search(keyword, num_results)
        
        try:
            import serpapi
            
            params = {
                "q": keyword,
                "api_key": self.api_key,
                "num": num_results,
                "engine": "google"
            }
            
            client = serpapi.Client(api_key=self.api_key)
            results = client.search(params)
            
            findings = []
            for result in results.get("organic_results", [])[:num_results]:
                findings.append({
                    'url': result.get('link', ''),
                    'title': result.get('title', ''),
                    'snippet': result.get('snippet', ''),
                    'source': 'serpapi_google',
                    'position': result.get('position'),
                    'crawled_at': datetime.now().isoformat()
                })
            
            return findings
            
        except ImportError:
            print("[!] serpapi not installed. Run: pip install google-search-results")
            return self._mock_search(keyword, num_results)
        except Exception as e:
            print(f"[!] SerpAPI error: {e}")
            return []
    
    def _mock_search(self, keyword: str, num_results: int) -> List[Dict]:
        """Fallback mock search."""
        return [{
            'url': f'https://example.com/result-{i}',
            'title': f'{keyword} - Search Result {i}',
            'snippet': f'Mock result for {keyword}',
            'source': 'mock_serpapi',
            'crawled_at': datetime.now().isoformat()
        } for i in range(num_results)]


# ============================================================================
# OPTION 2: OpenAI Agent (Intelligent Analysis)
# ============================================================================
class OpenAIAnalysisAgent:
    """
    Uses OpenAI to intelligently analyze search results.
    Get API key: https://platform.openai.com/
    """
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        if not self.api_key:
            print("[!] Warning: OPENAI_API_KEY not set. AI analysis disabled.")
            self.enabled = False
        else:
            self.enabled = True
    
    def analyze_reputation_risk(self, text: str, person_name: str) -> Dict:
        """Use OpenAI to analyze reputation risk."""
        if not self.enabled:
            return {'ai_risk_score': None, 'ai_analysis': 'AI disabled'}
        
        try:
            import openai
            openai.api_key = self.api_key
            
            prompt = f"""Analyze this text for reputation risks related to "{person_name}".

Text: {text}

Provide:
1. Risk level (LOW/MODERATE/HIGH/CRITICAL)
2. Main concerns (list)
3. Confidence score (0-1)
4. Brief summary

Format as JSON."""
            
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a reputation risk analyst."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=500
            )
            
            analysis_text = response.choices[0].message.content
            
            # Try to parse JSON
            try:
                analysis = json.loads(analysis_text)
            except:
                analysis = {
                    'risk_level': 'UNKNOWN',
                    'analysis': analysis_text
                }
            
            return analysis
            
        except ImportError:
            print("[!] openai not installed. Run: pip install openai")
            return {'error': 'OpenAI not available'}
        except Exception as e:
            print(f"[!] OpenAI error: {e}")
            return {'error': str(e)}
    
    def extract_entities(self, text: str) -> List[str]:
        """Extract named entities using OpenAI."""
        if not self.enabled:
            return []
        
        try:
            import openai
            openai.api_key = self.api_key
            
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "Extract key entities (people, organizations, locations) from text. Return as JSON list."},
                    {"role": "user", "content": text}
                ],
                temperature=0,
                max_tokens=200
            )
            
            entities_text = response.choices[0].message.content
            entities = json.loads(entities_text)
            return entities if isinstance(entities, list) else []
            
        except Exception as e:
            print(f"[!] Entity extraction error: {e}")
            return []


# ============================================================================
# OPTION 3: Browser Automation Agent (Selenium/Playwright)
# ============================================================================
class BrowserAutomationAgent:
    """
    Real browser automation for JavaScript-heavy sites.
    Requires: pip install selenium webdriver-manager
    """
    
    def __init__(self, headless: bool = True):
        self.headless = headless
        self.driver = None
    
    def initialize_browser(self):
        """Initialize Selenium WebDriver."""
        try:
            from selenium import webdriver
            from selenium.webdriver.chrome.service import Service
            from selenium.webdriver.chrome.options import Options
            from webdriver_manager.chrome import ChromeDriverManager
            
            options = Options()
            if self.headless:
                options.add_argument('--headless')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=options)
            
            print("[+] Browser automation initialized")
            return True
            
        except ImportError:
            print("[!] Selenium not installed. Run: pip install selenium webdriver-manager")
            return False
        except Exception as e:
            print(f"[!] Browser init error: {e}")
            return False
    
    def scrape_page(self, url: str, wait_time: int = 3) -> Dict:
        """Scrape a page with JavaScript rendering."""
        if not self.driver:
            if not self.initialize_browser():
                return {'error': 'Browser not available'}
        
        try:
            self.driver.get(url)
            time.sleep(wait_time)  # Wait for JS to load
            
            return {
                'url': url,
                'title': self.driver.title,
                'html': self.driver.page_source,
                'success': True
            }
            
        except Exception as e:
            print(f"[!] Scraping error: {e}")
            return {'error': str(e), 'success': False}
    
    def close(self):
        """Close browser."""
        if self.driver:
            self.driver.quit()


# ============================================================================
# OPTION 4: Social Media API Agents
# ============================================================================
class TwitterAPIAgent:
    """
    Real Twitter/X API integration.
    Get API key: https://developer.twitter.com/
    """
    
    def __init__(self, bearer_token: Optional[str] = None):
        self.bearer_token = bearer_token or os.getenv('TWITTER_BEARER_TOKEN')
        self.enabled = bool(self.bearer_token)
        if not self.enabled:
            print("[!] TWITTER_BEARER_TOKEN not set")
    
    def search_tweets(self, query: str, max_results: int = 10) -> List[Dict]:
        """Search tweets using Twitter API v2."""
        if not self.enabled:
            return []
        
        try:
            url = "https://api.twitter.com/2/tweets/search/recent"
            headers = {"Authorization": f"Bearer {self.bearer_token}"}
            params = {
                "query": query,
                "max_results": max_results,
                "tweet.fields": "created_at,public_metrics,author_id"
            }
            
            response = requests.get(url, headers=headers, params=params)
            
            if response.status_code == 200:
                data = response.json()
                tweets = []
                
                for tweet in data.get('data', []):
                    tweets.append({
                        'url': f"https://twitter.com/i/web/status/{tweet['id']}",
                        'title': f"Tweet about {query}",
                        'snippet': tweet['text'],
                        'author': tweet.get('author_id', 'unknown'),
                        'post_date': tweet.get('created_at'),
                        'engagement': tweet.get('public_metrics', {}),
                        'source': 'twitter_api',
                        'crawled_at': datetime.now().isoformat()
                    })
                
                return tweets
            else:
                print(f"[!] Twitter API error: {response.status_code}")
                return []
                
        except Exception as e:
            print(f"[!] Twitter search error: {e}")
            return []


# ============================================================================
# UNIFIED AGENTIC ORCHESTRATOR
# ============================================================================
class RealAgenticOrchestrator:
    """
    Combines all real AI agents into one unified system.
    """
    
    def __init__(self):
        self.serp_agent = SerpAPIAgent()
        self.openai_agent = OpenAIAnalysisAgent()
        self.browser_agent = BrowserAutomationAgent()
        self.twitter_agent = TwitterAPIAgent()
    
    def comprehensive_search(
        self, 
        person_name: str, 
        keywords: List[str],
        use_ai_analysis: bool = True,
        use_browser: bool = False
    ) -> List[Dict]:
        """
        Run comprehensive agentic search with all tools.
        """
        all_results = []
        
        for keyword in keywords:
            print(f"\n[+] Agentic search for: {keyword}")
            
            # 1. Google search via SerpAPI
            print("  → SerpAPI Google search...")
            serp_results = self.serp_agent.search(keyword, num_results=5)
            all_results.extend(serp_results)
            
            # 2. Twitter search (if enabled)
            print("  → Twitter API search...")
            twitter_results = self.twitter_agent.search_tweets(keyword, max_results=3)
            all_results.extend(twitter_results)
            
            # 3. AI Analysis (if enabled)
            if use_ai_analysis and self.openai_agent.enabled:
                print("  → OpenAI risk analysis...")
                for result in serp_results[:3]:  # Analyze top 3
                    analysis = self.openai_agent.analyze_reputation_risk(
                        result.get('snippet', ''), 
                        person_name
                    )
                    result['ai_analysis'] = analysis
            
            # 4. Browser automation (if needed)
            if use_browser:
                print("  → Browser automation (JavaScript sites)...")
                for result in serp_results[:2]:  # Scrape top 2
                    scraped = self.browser_agent.scrape_page(result['url'])
                    result['full_html'] = scraped.get('html', '')[:500]
            
            time.sleep(1)  # Rate limiting
        
        return all_results
    
    def cleanup(self):
        """Clean up resources."""
        self.browser_agent.close()


# ============================================================================
# USAGE EXAMPLES
# ============================================================================
def demo_real_agents():
    """Demonstrate real agentic AI usage."""
    
    print("="*60)
    print("REAL AGENTIC AI DEMO")
    print("="*60)
    
    orchestrator = RealAgenticOrchestrator()
    
    # Search with real AI agents
    results = orchestrator.comprehensive_search(
        person_name="Elon Musk",
        keywords=["Elon Musk controversy", "Elon Musk lawsuit"],
        use_ai_analysis=True,
        use_browser=False  # Set True if you want browser automation
    )
    
    print(f"\n[✓] Found {len(results)} results via agentic AI")
    
    # Cleanup
    orchestrator.cleanup()
    
    return results


if __name__ == "__main__":
    # To use this, set environment variables:
    # export SERPAPI_KEY="your_key"
    # export OPENAI_API_KEY="your_key"
    # export TWITTER_BEARER_TOKEN="your_token"
    
    results = demo_real_agents()
    
    # Print sample result
    if results:
        print("\nSample result:")
        print(json.dumps(results[0], indent=2))
