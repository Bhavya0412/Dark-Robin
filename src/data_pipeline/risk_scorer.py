"""
Risk scoring engine to analyze found content for potential reputation damage.
Uses keyword matching, sentiment analysis, and severity scoring.
"""
import re
from typing import Dict, Tuple
from datetime import datetime


class RiskScorer:
    """Calculate risk scores for misinformation content."""
    
    # Risk levels and their base scores
    CRITICAL_KEYWORDS = {
        'scam': 0.9, 'fraud': 0.9, 'criminal': 0.85, 'illegal': 0.85,
        'stolen': 0.8, 'hack': 0.8, 'breach': 0.8, 'leaked': 0.75,
        'lawsuit': 0.7, 'allegation': 0.65, 'scandal': 0.7
    }
    
    HIGH_KEYWORDS = {
        'fake': 0.6, 'misleading': 0.6, 'false': 0.6, 'lie': 0.65,
        'deceptive': 0.6, 'manipulate': 0.6, 'cheat': 0.65
    }
    
    MODERATE_KEYWORDS = {
        'controversy': 0.5, 'complaint': 0.5, 'dispute': 0.45,
        'questionable': 0.4, 'suspicious': 0.5, 'concern': 0.4
    }
    
    # Evidence type multipliers
    EVIDENCE_MULTIPLIERS = {
        'screenshot': 1.2,      # Visual proof
        'archive': 1.15,        # Archived page
        'video': 1.3,           # Video evidence
        'document': 1.25,       # Document leak
        'text_only': 1.0        # Text mention only
    }
    
    # Source credibility factors
    SOURCE_CREDIBILITY = {
        'news_site': 1.2,
        'social_media': 1.0,
        'forum': 0.9,
        'blog': 0.85,
        'dark_web': 1.1,        # Higher because it indicates worse exposure
        'unknown': 0.8
    }
    
    def __init__(self):
        """Initialize the risk scorer."""
        pass
    
    def score_content(
        self, 
        title: str = '', 
        content: str = '', 
        url: str = '',
        evidence_type: str = 'text_only',
        source_type: str = 'unknown',
        post_date: datetime = None
    ) -> Tuple[float, Dict[str, any]]:
        """
        Score content for reputation risk.
        
        Returns:
            Tuple of (risk_score, details_dict)
            risk_score is 0.0 to 1.0 where 1.0 is critical
        """
        text = f"{title} {content}".lower()
        
        # Base score from keyword matching
        keyword_score = self._calculate_keyword_score(text)
        
        # Context scoring
        context_score = self._calculate_context_score(text)
        
        # Recency boost (more recent = higher urgency)
        recency_multiplier = self._calculate_recency_multiplier(post_date)
        
        # Evidence type multiplier
        evidence_multiplier = self.EVIDENCE_MULTIPLIERS.get(evidence_type, 1.0)
        
        # Source credibility
        source_multiplier = self._detect_source_credibility(url, source_type)
        
        # Combine scores
        base_score = (keyword_score * 0.6) + (context_score * 0.4)
        final_score = min(1.0, base_score * recency_multiplier * evidence_multiplier * source_multiplier)
        
        details = {
            'keyword_score': round(keyword_score, 3),
            'context_score': round(context_score, 3),
            'recency_multiplier': round(recency_multiplier, 3),
            'evidence_multiplier': round(evidence_multiplier, 3),
            'source_multiplier': round(source_multiplier, 3),
            'risk_level': self._classify_risk_level(final_score),
            'matched_critical_terms': self._extract_matched_terms(text, self.CRITICAL_KEYWORDS),
            'matched_high_terms': self._extract_matched_terms(text, self.HIGH_KEYWORDS)
        }
        
        return round(final_score, 3), details
    
    def _calculate_keyword_score(self, text: str) -> float:
        """Calculate score based on keyword presence and frequency."""
        max_score = 0.0
        total_score = 0.0
        match_count = 0
        
        # Check critical keywords
        for keyword, score in self.CRITICAL_KEYWORDS.items():
            if keyword in text:
                frequency = text.count(keyword)
                contribution = min(score * (1 + (frequency - 1) * 0.1), score * 1.3)
                total_score += contribution
                match_count += frequency
                max_score = max(max_score, score)
        
        # Check high keywords
        for keyword, score in self.HIGH_KEYWORDS.items():
            if keyword in text:
                frequency = text.count(keyword)
                contribution = min(score * (1 + (frequency - 1) * 0.1), score * 1.3)
                total_score += contribution
                match_count += frequency
                max_score = max(max_score, score)
        
        # Check moderate keywords
        for keyword, score in self.MODERATE_KEYWORDS.items():
            if keyword in text:
                frequency = text.count(keyword)
                contribution = min(score * (1 + (frequency - 1) * 0.1), score * 1.3)
                total_score += contribution
                match_count += frequency
        
        # Normalize: use max score but boost if multiple matches
        if match_count == 0:
            return 0.2  # Baseline risk if mentioned at all
        
        # Return max score boosted by additional matches
        boost = min(0.2, (match_count - 1) * 0.05)
        return min(1.0, max_score + boost)
    
    def _calculate_context_score(self, text: str) -> float:
        """Analyze context and sentiment for additional risk signals."""
        score = 0.0
        
        # Negative sentiment patterns
        negative_patterns = [
            (r'\b(never|not|don\'t|avoid)\s+trust', 0.3),
            (r'\b(warning|alert|danger|beware)', 0.25),
            (r'\b(victim|victims)\s+(of|to)', 0.3),
            (r'\b(caught|exposed|revealed)\s+(as|to be)', 0.3),
            (r'\b(arrested|charged|convicted)', 0.4),
            (r'\b(evidence|proof)\s+(of|that|shows)', 0.2)
        ]
        
        for pattern, weight in negative_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                score += weight
        
        # Financial context (often higher stakes)
        financial_terms = ['money', 'payment', 'credit card', 'bank', 'account', 'investment', '$']
        if any(term in text for term in financial_terms):
            score += 0.15
        
        # Personal data context
        pii_terms = ['ssn', 'social security', 'passport', 'driver license', 'personal information']
        if any(term in text for term in pii_terms):
            score += 0.2
        
        return min(1.0, score)
    
    def _calculate_recency_multiplier(self, post_date: datetime = None) -> float:
        """More recent posts are more urgent."""
        if post_date is None:
            return 1.0  # Neutral if unknown
        
        days_old = (datetime.now() - post_date).days
        
        if days_old < 7:
            return 1.3      # Very recent
        elif days_old < 30:
            return 1.15     # Recent
        elif days_old < 90:
            return 1.05     # Somewhat recent
        elif days_old < 365:
            return 1.0      # Older but relevant
        else:
            return 0.9      # Old, less urgent
    
    def _detect_source_credibility(self, url: str, source_type: str) -> float:
        """Determine source credibility based on URL and type."""
        url_lower = url.lower()
        
        # Dark web indicators
        if '.onion' in url_lower or 'tor' in url_lower:
            return self.SOURCE_CREDIBILITY['dark_web']
        
        # News sites
        news_domains = ['bbc.', 'cnn.', 'reuters.', 'nytimes.', 'theguardian.', 'wsj.']
        if any(domain in url_lower for domain in news_domains):
            return self.SOURCE_CREDIBILITY['news_site']
        
        # Social media
        social_domains = ['twitter.', 'facebook.', 'reddit.', 'linkedin.', 'instagram.']
        if any(domain in url_lower for domain in social_domains):
            return self.SOURCE_CREDIBILITY['social_media']
        
        # Use provided source type
        return self.SOURCE_CREDIBILITY.get(source_type, self.SOURCE_CREDIBILITY['unknown'])
    
    def _classify_risk_level(self, score: float) -> str:
        """Classify numerical score into risk level."""
        if score >= 0.75:
            return 'CRITICAL'
        elif score >= 0.6:
            return 'HIGH'
        elif score >= 0.4:
            return 'MODERATE'
        elif score >= 0.2:
            return 'LOW'
        else:
            return 'MINIMAL'
    
    def _extract_matched_terms(self, text: str, keyword_dict: Dict[str, float]) -> list:
        """Extract which specific terms were matched."""
        return [kw for kw in keyword_dict.keys() if kw in text]


# Singleton instance
_scorer_instance = None

def get_risk_scorer() -> RiskScorer:
    """Get or create the global risk scorer instance."""
    global _scorer_instance
    if _scorer_instance is None:
        _scorer_instance = RiskScorer()
    return _scorer_instance
