#!/usr/bin/env python3
"""
Run this file once to generate the base project structure
for the Personal Reputation & Misinformation Tracker.

Usage:
    python setup_project.py
"""

from pathlib import Path

# Root directory = where this script lives
BASE_DIR = Path(__file__).resolve().parent


def make_dirs():
    dirs = [
        "src",
        "src/cli",
        "src/crawlers",
        "src/crawlers/direct",
        "src/crawlers/agent",
        "src/data_pipeline",
        "input",
        "output",
        "output/crawlers",
    ]
    for d in dirs:
        path = BASE_DIR / d
        path.mkdir(parents=True, exist_ok=True)
        print(f"[+] Dir ensured: {path}")


def write_file(rel_path: str, content: str, overwrite: bool = False):
    path = BASE_DIR / rel_path
    if path.exists() and not overwrite:
        print(f"[=] Skipping existing file: {path}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"[+] File written: {path}")


def create_init_files():
    init_paths = [
        "src/__init__.py",
        "src/cli/__init__.py",
        "src/crawlers/__init__.py",
        "src/crawlers/direct/__init__.py",
        "src/crawlers/agent/__init__.py",
        "src/data_pipeline/__init__.py",
    ]
    for rel in init_paths:
        write_file(rel, "# auto-generated package init\n", overwrite=False)


def create_schemas_py():
    content = '''from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Optional, Literal, List
from pathlib import Path
import json


SourceType = Literal["agent", "direct"]


@dataclass
class UnifiedResult:
    \"\"\"Unified schema for all crawling modes (direct + agentic).\"\"\"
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
    \"\"\"Save a list of UnifiedResult objects to JSON.\"\"\"
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    data = [unified_result_to_dict(r) for r in results]
    with p.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
'''
    write_file("src/data_pipeline/schemas.py", content)


def create_custom_crawler_adapter_py():
    content = '''\"\"\"Adapter layer for your DIRECT crawler.

Replace the TODO with calls into your own crawler implementation
(e.g. DarkWeb_Crawler) so that it returns a list of UnifiedResult objects.
\"\"\"

from datetime import datetime
from typing import List, Optional

from src.data_pipeline.schemas import UnifiedResult


def parse_date(raw_date: Optional[str]) -> Optional[datetime]:
    if not raw_date:
        return None
    try:
        # Adjust this if your date format is different
        return datetime.fromisoformat(raw_date)
    except Exception:
        return None


def run_custom_crawler(
    person_id: str,
    keywords: list[str],
) -> List[UnifiedResult]:
    \"\"\"ENTRY POINT for DIRECT mode.

    TODO:
    - Import your actual crawler (e.g. DarkWeb_Crawler)
    - For each keyword, call your crawler
    - Map its raw results into UnifiedResult objects and return them
    \"\"\"

    unified_results: List[UnifiedResult] = []

    # Example skeleton (to be replaced with real integration):
    #
    # from src.crawlers.direct.darkweb_crawler.crawler import crawl_darkweb_for_keyword
    # for kw in keywords:
    #     raw_results = crawl_darkweb_for_keyword(kw)
    #     for item in raw_results:
    #         unified_results.append(
    #             UnifiedResult(
    #                 person_id=person_id,
    #                 misinfo_keyword=kw,
    #                 source="direct",
    #                 url=item.get("url", ""),
    #                 title=item.get("title"),
    #                 author=item.get("author"),
    #                 post_date=parse_date(item.get("date")),
    #                 content_snippet=item.get("snippet"),
    #                 screenshot_path=item.get("screenshot_path"),
    #                 risk_score=float(item.get("risk_score", 0.0)),
    #                 evidence_type=item.get("evidence_type", "text_only"),
    #             )
    #         )

    return unified_results
'''
    write_file("src/crawlers/direct/custom_crawler_adapter.py", content)


def create_crawler_orchestrator_py():
    content = '''import argparse
import json
from typing import List

from src.data_pipeline.schemas import UnifiedResult, save_unified_results
from src.crawlers.direct.custom_crawler_adapter import run_custom_crawler
# Agentic (Nanobrowser / Robin) integrations will be plugged in later.
# from src.crawlers.agent.nanobrowser_adapter import run_nanobrowser_agent
# from src.crawlers.agent.robin_adapter import run_robin_agent


def parse_args():
    parser = argparse.ArgumentParser(
        description="Reputation Misinfo Tracker - Crawl Orchestrator"
    )

    parser.add_argument(
        "--mode",
        choices=["direct", "agent"],
        required=True,
        help="Crawling mode: 'direct' (your crawler) or 'agent' (Nanobrowser/Robin).",
    )

    parser.add_argument(
        "--keywords",
        required=True,
        help="Path to processed_keywords.json from SpiderFoot (gexf_to_keywords.py).",
    )

    parser.add_argument(
        "--person-id",
        required=True,
        help="ID or label for the person/company being monitored.",
    )

    parser.add_argument(
        "--output",
        default="output/crawlers/unified_results.json",
        help="Path where unified_results.json will be saved.",
    )

    parser.add_argument(
        "--agent-type",
        choices=["surface", "darkweb", "both"],
        default="surface",
        help="When mode=agent, which agentic channels to use.",
    )

    return parser.parse_args()


def load_keywords(path: str) -> list[str]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Expected structure:
    # [
    #   {"keyword": "John Doe scam", "confidence": 0.95, "priority": 1},
    #   ...
    # ]
    return [item["keyword"] for item in data]


def run_direct_mode(person_id: str, keywords: list[str]) -> List[UnifiedResult]:
    print(f"[+] Running DIRECT crawler for {len(keywords)} keywords...")
    return run_custom_crawler(person_id=person_id, keywords=keywords)


def run_agent_mode(person_id: str, keywords: list[str], agent_type: str) -> List[UnifiedResult]:
    # Placeholder – to be implemented with Nanobrowser + Robin integration.
    print(f"[!] AGENT mode selected ({agent_type}), but agentic crawlers not wired yet.")
    return []


def main():
    args = parse_args()
    keywords = load_keywords(args.keywords)
    print(f"[+] Loaded {len(keywords)} keywords from {args.keywords}")

    if args.mode == "direct":
        results = run_direct_mode(args.person_id, keywords)
    else:
        results = run_agent_mode(args.person_id, keywords, args.agent_type)

    save_unified_results(results, args.output)
    print(f"[✓] Saved {len(results)} unified results → {args.output}")


if __name__ == "__main__":
    main()
'''
    write_file("src/cli/crawler_orchestrator.py", content)


def create_gitkeep_like_files():
    # Just to keep folders visible / trackable if you use git
    write_file("input/.gitkeep", "# input files (SpiderFoot GEXF, test JSON, etc.)\n")
    write_file("output/.gitkeep", "# output root\n")
    write_file("output/crawlers/.gitkeep", "# unified_results.json and raw crawler outputs\n")


def main():
    print("[*] Setting up project structure...")
    make_dirs()
    create_init_files()
    create_schemas_py()
    create_custom_crawler_adapter_py()
    create_crawler_orchestrator_py()
    create_gitkeep_like_files()
    print("[✓] Done. You can now:")
    print("    - Drop your DarkWeb_Crawler code into src/crawlers/direct/")
    print("    - Wire it inside run_custom_crawler() in custom_crawler_adapter.py")
    print("    - Run: python -m src.cli.crawler_orchestrator --help")


if __name__ == "__main__":
    main()
