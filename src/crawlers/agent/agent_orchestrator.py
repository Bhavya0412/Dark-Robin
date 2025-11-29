"""
Agent orchestrator that coordinates surface and dark web agentic crawlers.
"""
from typing import List, Dict
from datetime import datetime

from src.crawlers.agent.surface_web_agent import search_surface_web
from src.crawlers.direct.darkweb_crawler import search_darkweb
from src.data_pipeline.schemas import UnifiedResult
from src.data_pipeline.risk_scorer import get_risk_scorer


def parse_date(raw_date: str = None) -> datetime:
    """Parse date string to datetime."""
    if not raw_date:
        return None
    try:
        return datetime.fromisoformat(raw_date)
    except:
        return None


def run_agent_crawler(
    person_id: str,
    keywords: List[str],
    agent_type: str = 'both'
) -> List[UnifiedResult]:
    """
    Run agentic crawlers across surface and/or dark web.
    
    Args:
        person_id: Person/company being monitored
        keywords: Search keywords
        agent_type: 'surface', 'darkweb', or 'both'
        
    Returns:
        List of UnifiedResult objects
    """
    unified_results = []
    scorer = get_risk_scorer()
    
    raw_results = []
    
    # Surface web agent
    if agent_type in ['surface', 'both']:
        print("[+] Running surface web agent...")
        surface_results = search_surface_web(keywords)
        for item in surface_results:
            item['agent_source'] = 'surface'
        raw_results.extend(surface_results)
    
    # Dark web agent
    if agent_type in ['darkweb', 'both']:
        print("[+] Running dark web agent...")
        dark_results = search_darkweb(keywords, use_tor=False)  # Simulated mode
        for item in dark_results:
            item['agent_source'] = 'darkweb'
        raw_results.extend(dark_results)
    
    print(f"[+] Processing {len(raw_results)} agent results...")
    
    # Map to unified schema
    for item in raw_results:
        post_date = parse_date(item.get('post_date'))
        
        # Calculate risk score
        risk_score, risk_details = scorer.score_content(
            title=item.get('title', ''),
            content=item.get('snippet', ''),
            url=item.get('url', ''),
            evidence_type='text_only',
            source_type=item.get('agent_source', 'unknown'),
            post_date=post_date
        )
        
        # Match keyword
        matched_keyword = keywords[0] if keywords else 'unknown'
        for kw in keywords:
            if kw.lower() in str(item.get('title', '')).lower() or \
               kw.lower() in str(item.get('snippet', '')).lower():
                matched_keyword = kw
                break
        
        unified_results.append(
            UnifiedResult(
                person_id=person_id,
                misinfo_keyword=matched_keyword,
                source='agent',
                url=item.get('url', ''),
                title=item.get('title'),
                author=item.get('author'),
                post_date=post_date,
                content_snippet=item.get('snippet'),
                screenshot_path=None,
                risk_score=risk_score,
                evidence_type='text_only'
            )
        )
    
    # Sort by risk score
    unified_results.sort(key=lambda x: x.risk_score, reverse=True)
    
    return unified_results
