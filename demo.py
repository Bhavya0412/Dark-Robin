#!/usr/bin/env python3
"""
Complete end-to-end demo of the Dark Robin reputation monitoring system.
This demonstrates the full pipeline from keyword generation to report creation.
"""
import subprocess
import sys
from pathlib import Path


def run_command(cmd: list, description: str):
    """Run a command and print status."""
    print(f"\n{'='*60}")
    print(f"🔸 {description}")
    print(f"{'='*60}")
    print(f"Command: {' '.join(cmd)}\n")
    
    result = subprocess.run(cmd, shell=True, capture_output=False, text=True)
    
    if result.returncode != 0:
        print(f"❌ Error: Command failed with exit code {result.returncode}")
        return False
    
    print(f"✅ {description} completed successfully")
    return True


def main():
    """Run complete demo workflow."""
    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║          Dark Robin - Reputation Monitoring Demo            ║
║                                                              ║
║  This demo will walk through the complete workflow:         ║
║  1. Generate keywords                                        ║
║  2. Run crawlers (both direct and agent modes)              ║
║  3. Generate HTML and JSON reports                           ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
""")
    
    person_name = input("Enter person/company name to monitor (e.g., 'John Doe'): ").strip()
    
    if not person_name:
        person_name = "John Doe"
        print(f"Using default: {person_name}")
    
    print(f"\n📌 Monitoring: {person_name}")
    
    # Step 1: Generate synthetic keywords
    if not run_command(
        [
            sys.executable, "-m", "src.cli.gexf_to_keywords",
            "--synthetic",
            "--person", person_name,
            "--output", "input/processed_keywords.json",
            "--limit", "10"
        ],
        "Step 1: Generate Keywords"
    ):
        return
    
    # Step 2: Run Direct Mode Crawler
    if not run_command(
        [
            sys.executable, "-m", "src.cli.crawler_orchestrator",
            "--mode", "direct",
            "--keywords", "input/processed_keywords.json",
            "--person-id", person_name,
            "--output", "output/crawlers/direct_results.json"
        ],
        "Step 2: Run Direct Crawler (Dark Web)"
    ):
        return
    
    # Step 3: Run Agent Mode Crawler
    if not run_command(
        [
            sys.executable, "-m", "src.cli.crawler_orchestrator",
            "--mode", "agent",
            "--keywords", "input/processed_keywords.json",
            "--person-id", person_name,
            "--agent-type", "both",
            "--output", "output/crawlers/agent_results.json"
        ],
        "Step 3: Run Agent Crawler (Surface + Dark Web)"
    ):
        return
    
    # Step 4: Generate Reports for Direct Results
    if not run_command(
        [
            sys.executable, "-m", "src.cli.generate_report",
            "--input", "output/crawlers/direct_results.json",
            "--person-id", person_name,
            "--output-html", "output/direct_report.html",
            "--output-json", "output/direct_summary.json"
        ],
        "Step 4: Generate Direct Mode Report"
    ):
        return
    
    # Step 5: Generate Reports for Agent Results
    if not run_command(
        [
            sys.executable, "-m", "src.cli.generate_report",
            "--input", "output/crawlers/agent_results.json",
            "--person-id", person_name,
            "--output-html", "output/agent_report.html",
            "--output-json", "output/agent_summary.json"
        ],
        "Step 5: Generate Agent Mode Report"
    ):
        return
    
    print(f"""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║                    ✅ Demo Complete!                         ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝

📊 Generated Reports:
   - Direct Mode HTML: output/direct_report.html
   - Agent Mode HTML:  output/agent_report.html
   - Direct Summary:   output/direct_summary.json
   - Agent Summary:    output/agent_summary.json

📂 Raw Results:
   - Direct Crawler: output/crawlers/direct_results.json
   - Agent Crawler:  output/crawlers/agent_results.json

🌐 Next Steps:
   1. Open the HTML reports in your browser
   2. Review the JSON summaries for API integration
   3. Customize keywords in input/processed_keywords.json
   4. Set up automated monitoring with cron/scheduled tasks

💡 Tips:
   - For real Tor access, ensure Tor is running on port 9050
   - Integrate with SpiderFoot for OSINT reconnaissance
   - Customize risk scoring in src/data_pipeline/risk_scorer.py
""")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Demo interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Demo failed with error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
