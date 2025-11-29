import argparse
import json
from typing import List

from src.data_pipeline.schemas import UnifiedResult, save_unified_results
from src.crawlers.direct.custom_crawler_adapter import run_custom_crawler
from src.crawlers.agent.agent_orchestrator import run_agent_crawler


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
    """Run agentic AI crawler mode."""
    
    if AGENTIC_AI_AVAILABLE:
        print(f"[+] 🤖 Running REAL AGENTIC AI mode for {len(keywords)} keywords...")
        print(f"[+] Using LangChain + OpenAI with ReAct framework")
        
        try:
            # Initialize real agentic AI
            agent = ReputationMonitoringAgent()
            scorer = get_risk_scorer()
            
            # Run agentic investigation
            results = []
            keyword_strings = [kw['keyword'] if isinstance(kw, dict) else kw for kw in keywords]
            
            print(f"\n[+] Agent is investigating '{person_id}'...")
            report = agent.quick_search(keyword_strings)
            
            # Convert agent findings to UnifiedResult format
            for finding in report:
                if finding.get('success'):
                    # Parse agent's findings into structured format
                    content = finding.get('findings', '')
                    keyword = finding.get('keyword', '')
                    
                    # Score the content
                    risk_score, risk_details = scorer.score_content(
                        title=f"Agent finding for {keyword}",
                        content=content,
                        url='',
                        evidence_type='ai_analysis',
                        source_type='agentic_ai'
                    )
                    
                    results.append(
                        UnifiedResult(
                            person_id=person_id,
                            misinfo_keyword=keyword,
                            source='agent',
                            url='agentic_ai://investigation',
                            title=f"Agentic AI Investigation: {keyword}",
                            author='LangChain Agent',
                            post_date=None,
                            content_snippet=content[:500],
                            screenshot_path=None,
                            risk_score=risk_score,
                            evidence_type='ai_analysis'
                        )
                    )
            
            print(f"[✓] Agentic AI completed investigation with {len(results)} findings")
            return results
            
        except Exception as e:
            print(f"[!] Agentic AI error: {e}")
            print(f"[!] Falling back to simulated mode...")
            # Fall through to simulated mode
    
    # Fallback to simulated agents
    print(f"[+] Running SIMULATED agent mode (set OPENAI_API_KEY for real AI)")
    return run_agent_crawler(person_id=person_id, keywords=keywords, agent_type=agent_type)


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
