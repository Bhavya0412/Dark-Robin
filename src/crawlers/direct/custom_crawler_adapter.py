"""Adapter layer for your DIRECT crawler.

Integrates the dark web crawler and maps results to UnifiedResult schema.
"""

from datetime import datetime
from typing import List, Optional

from src.data_pipeline.schemas import UnifiedResult
from src.crawlers.direct.darkweb_crawler import search_darkweb
from src.data_pipeline.risk_scorer import get_risk_scorer


def parse_date(raw_date: Optional[str]) -> Optional[datetime]:
    if not raw_date:
        return None
    try:
        # Try ISO format first
        return datetime.fromisoformat(raw_date)
    except Exception:
        try:
            # Try common date formats
            from dateutil import parser
            return parser.parse(raw_date)
        except:
            return None


def run_custom_crawler(
    person_id: str,
    keywords: list[str],
    use_tor: bool = False
) -> List[UnifiedResult]:
    """ENTRY POINT for DIRECT mode.
    
    Runs dark web crawler and maps results to UnifiedResult schema.
    
    Args:
        person_id: Person/company being monitored
        keywords: List of search keywords
        use_tor: Whether to use Tor proxy (requires Tor running on 9050)
    
    Returns:
        List of UnifiedResult objects with risk scores
    """
    unified_results: List[UnifiedResult] = []
    
    # Initialize risk scorer
    scorer = get_risk_scorer()
    
    print(f"[+] Running dark web crawler for {len(keywords)} keywords...")
    
    # Search dark web for all keywords
    raw_results = search_darkweb(keywords, use_tor=use_tor)
    
    print(f"[+] Found {len(raw_results)} raw results, processing...")
    
    # Map raw results to UnifiedResult schema
    for item in raw_results:
        # Parse date
        post_date = parse_date(item.get('post_date'))
        
        # Calculate risk score
        risk_score, risk_details = scorer.score_content(
            title=item.get('title', ''),
            content=item.get('snippet', ''),
            url=item.get('url', ''),
            evidence_type='text_only',  # Can be enhanced with screenshot support
            source_type='dark_web',
            post_date=post_date
        )
        
        # Determine which keyword matched (use first matching one)
        matched_keyword = None
        for kw in keywords:
            if kw.lower() in item.get('title', '').lower() or kw.lower() in item.get('snippet', '').lower():
                matched_keyword = kw
                break
        
        if not matched_keyword:
            matched_keyword = keywords[0] if keywords else 'unknown'
        
        unified_results.append(
            UnifiedResult(
                person_id=person_id,
                misinfo_keyword=matched_keyword,
                source="direct",
                url=item.get('url', ''),
                title=item.get('title'),
                author=item.get('author'),
                post_date=post_date,
                content_snippet=item.get('snippet'),
                screenshot_path=None,  # Could be enhanced with screenshot capability
                risk_score=risk_score,
                evidence_type='text_only'
            )
        )
    
    # Sort by risk score (highest first)
    unified_results.sort(key=lambda x: x.risk_score, reverse=True)
    
    return unified_results
