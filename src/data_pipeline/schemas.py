from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Optional, Literal, List
from pathlib import Path
import json


SourceType = Literal["agent", "direct"]


@dataclass
class UnifiedResult:
    """Unified schema for all crawling modes (direct + agentic)."""
    person_id: str
    misinfo_keyword: str
    source: SourceType           # "agent" or "direct"
    url: str
    title: Optional[str] = None
    author: Optional[str] = None
    post_date: Optional[datetime] = None
    content_snippet: Optional[str] = None
    screenshot_path: Optional[str] = None
    risk_score: float = 0.0
    evidence_type: str = "text_only"   # e.g. "screenshot", "archive", etc.


def unified_result_to_dict(result: UnifiedResult) -> dict:
    d = asdict(result)
    if d["post_date"] is not None:
        d["post_date"] = d["post_date"].isoformat()
    return d


def save_unified_results(results: List[UnifiedResult], path: str) -> None:
    """Save a list of UnifiedResult objects to JSON."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    data = [unified_result_to_dict(r) for r in results]
    with p.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
