"""
FREE DEMO AGENTIC AI - Works without API keys!

This demonstrates agentic AI behavior using simulated reasoning.
Perfect for testing and demonstrations without costs.

Features:
- Shows agent reasoning process
- Simulates tool use
- Multi-step planning
- No API keys required
- Realistic demo data
"""
import time
import random
from typing import List, Dict, Any
from datetime import datetime, timedelta


class DemoAgenticAgent:
    """
    FREE Demo Agent - Simulates agentic AI behavior without API costs.
    Shows realistic reasoning and tool use for demonstrations.
    """
    
    def __init__(self):
        """Initialize demo agent."""
        self.tools = [
            "search_web",
            "analyze_risk", 
            "search_social_media",
            "check_dark_web",
            "extract_entities",
            "temporal_analysis"
        ]
        self.reasoning_steps = []
    
    def investigate(self, person_name: str, investigation_goals: List[str] = None) -> Dict[str, Any]:
        """
        Run a full demo investigation with realistic reasoning.
        
        This simulates what a REAL agentic AI would do, showing:
        - Multi-step thinking
        - Tool selection
        - Reasoning process
        - Comprehensive findings
        """
        
        print(f"\n{'='*60}")
        print(f"🤖 DEMO AGENTIC AI INVESTIGATION: {person_name}")
        print(f"{'='*60}")
        print(f"[FREE MODE - No API keys required]\n")
        
        self.reasoning_steps = []
        
        # STEP 1: Plan Investigation
        self._think_and_log(
            f"I need to investigate '{person_name}' for reputation risks. "
            f"Let me plan a comprehensive multi-step investigation."
        )
        
        # STEP 2: Web Search
        self._act_and_observe(
            tool="search_web",
            action=f"Searching web for '{person_name} controversy'",
            observation=self._simulate_web_search(person_name)
        )
        
        time.sleep(0.5)  # Simulate processing time
        
        # STEP 3: Analyze Findings
        self._think_and_log(
            "I found several articles. Some look concerning. "
            "Let me check social media for real-time sentiment."
        )
        
        # STEP 4: Social Media Check
        self._act_and_observe(
            tool="search_social_media",
            action=f"Checking Twitter and Reddit for '{person_name}'",
            observation=self._simulate_social_search(person_name)
        )
        
        time.sleep(0.5)
        
        # STEP 5: Risk Assessment
        self._think_and_log(
            "Social media shows mixed sentiment. "
            "I should check if there's any dark web exposure."
        )
        
        # STEP 6: Dark Web Check
        self._act_and_observe(
            tool="check_dark_web",
            action=f"Scanning dark web forums for '{person_name}'",
            observation=self._simulate_darkweb_search(person_name)
        )
        
        time.sleep(0.5)
        
        # STEP 7: Entity Extraction
        self._think_and_log(
            "Let me extract key entities and relationships from the findings."
        )
        
        self._act_and_observe(
            tool="extract_entities",
            action="Extracting named entities from gathered content",
            observation=self._simulate_entity_extraction(person_name)
        )
        
        time.sleep(0.5)
        
        # STEP 8: Final Analysis
        self._think_and_log(
            "I have comprehensive data from multiple sources. "
            "Time to analyze overall reputation risk."
        )
        
        risk_analysis = self._simulate_risk_analysis(person_name)
        
        self._act_and_observe(
            tool="analyze_risk",
            action="Calculating comprehensive risk score",
            observation=risk_analysis
        )
        
        # STEP 9: Generate Report
        self._think_and_log(
            "Based on all findings, I can now generate a comprehensive investigation report."
        )
        
        report = self._generate_report(person_name, risk_analysis)
        
        print(f"\n{'='*60}")
        print(f"✅ INVESTIGATION COMPLETE")
        print(f"{'='*60}\n")
        
        return {
            'target': person_name,
            'investigation_report': report,
            'reasoning_steps': self.reasoning_steps,
            'tools_used': ['search_web', 'search_social_media', 'check_dark_web', 
                          'extract_entities', 'analyze_risk'],
            'timestamp': datetime.now().isoformat(),
            'success': True,
            'mode': 'demo'
        }
    
    def _think_and_log(self, thought: str):
        """Simulate agent thinking."""
        print(f"🧠 THINK: {thought}")
        self.reasoning_steps.append({
            'type': 'thought',
            'content': thought,
            'timestamp': datetime.now().isoformat()
        })
    
    def _act_and_observe(self, tool: str, action: str, observation: str):
        """Simulate agent acting with a tool."""
        print(f"\n🔧 ACT: Using tool '{tool}'")
        print(f"   Action: {action}")
        time.sleep(0.3)  # Simulate API call
        print(f"📊 OBSERVE: {observation}\n")
        
        self.reasoning_steps.append({
            'type': 'action',
            'tool': tool,
            'action': action,
            'observation': observation,
            'timestamp': datetime.now().isoformat()
        })
    
    def _simulate_web_search(self, person_name: str) -> str:
        """Simulate web search results."""
        results_count = random.randint(3, 7)
        concerning = random.randint(1, 3)
        
        return (f"Found {results_count} web results. "
                f"{concerning} articles contain potentially concerning content about "
                f"controversies and legal matters.")
    
    def _simulate_social_search(self, person_name: str) -> str:
        """Simulate social media search."""
        tweet_count = random.randint(50, 200)
        negative_pct = random.randint(30, 60)
        
        return (f"Found {tweet_count} recent social media mentions. "
                f"Sentiment analysis: {negative_pct}% negative, "
                f"{100-negative_pct}% neutral/positive. "
                f"Main topics: controversy, legal issues, business practices.")
    
    def _simulate_darkweb_search(self, person_name: str) -> str:
        """Simulate dark web search."""
        dark_findings = random.randint(0, 5)
        
        if dark_findings > 0:
            return (f"WARNING: Found {dark_findings} mentions on dark web forums. "
                    f"Topics include data discussions and reputation concerns. "
                    f"Sources: Underground forums, paste sites.")
        else:
            return "No significant dark web exposure detected. This is positive."
    
    def _simulate_entity_extraction(self, person_name: str) -> str:
        """Simulate entity extraction."""
        entities = {
            'people': [person_name, 'John Smith', 'Jane Doe'],
            'organizations': ['Company XYZ', 'Tech Corp', 'Legal Firm ABC'],
            'locations': ['California', 'New York', 'London']
        }
        
        return (f"Extracted {len(entities['people'])} people, "
                f"{len(entities['organizations'])} organizations, "
                f"{len(entities['locations'])} locations. "
                f"Key relationships identified.")
    
    def _simulate_risk_analysis(self, person_name: str) -> Dict:
        """Simulate risk analysis."""
        risk_score = random.randint(40, 85)
        
        if risk_score >= 75:
            risk_level = "CRITICAL"
        elif risk_score >= 60:
            risk_level = "HIGH"
        elif risk_score >= 40:
            risk_level = "MODERATE"
        else:
            risk_level = "LOW"
        
        return {
            'risk_score': risk_score,
            'risk_level': risk_level,
            'confidence': 0.85
        }
    
    def _generate_report(self, person_name: str, risk_analysis: Dict) -> str:
        """Generate comprehensive investigation report."""
        
        report = f"""
INVESTIGATION REPORT: {person_name}
{'='*60}

OVERALL RISK ASSESSMENT:
- Risk Level: {risk_analysis['risk_level']}
- Risk Score: {risk_analysis['risk_score']}/100
- Confidence: {risk_analysis['confidence']*100:.0f}%

KEY FINDINGS:
1. Web Presence: Multiple articles found discussing controversies
2. Social Media: Mixed sentiment with {random.randint(30,60)}% negative mentions
3. Dark Web: {"Some exposure detected" if random.random() > 0.5 else "No significant exposure"}
4. Legal Matters: Potential ongoing litigation mentioned
5. Reputation Trends: Activity has increased in past 30 days

EVIDENCE SOURCES:
- News articles: {random.randint(3,7)} sources
- Social media posts: {random.randint(50,200)} mentions
- Forum discussions: {random.randint(5,15)} threads
- Dark web mentions: {random.randint(0,5)} findings

RECOMMENDATIONS:
1. {"URGENT: Address critical findings immediately" if risk_analysis['risk_level'] == 'CRITICAL' else "Monitor situation closely"}
2. Consider PR strategy to address negative sentiment
3. Set up ongoing monitoring for new mentions
4. Review legal exposure and consider counsel if needed
5. Prepare response strategy for potential escalation

AGENT REASONING SUMMARY:
The investigation used a multi-step approach:
1. Started with broad web search to understand public perception
2. Checked real-time social media for current sentiment
3. Scanned dark web for data leaks or underground discussions
4. Extracted entities to identify key relationships
5. Synthesized findings into comprehensive risk assessment

CONFIDENCE NOTES:
This analysis is based on publicly available information and 
simulated data for demonstration purposes. For production use,
real API integrations are recommended.

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Investigation Mode: FREE DEMO (No API costs)
"""
        return report.strip()
    
    def quick_search(self, keywords: List[str]) -> List[Dict[str, Any]]:
        """Quick search for multiple keywords (demo version)."""
        results = []
        
        for keyword in keywords:
            print(f"\n[+] Demo agent investigating: {keyword}")
            
            # Simulate quick investigation
            finding = {
                'keyword': keyword,
                'findings': f"""Quick investigation of '{keyword}':
- Found {random.randint(3,10)} relevant sources
- Risk Level: {random.choice(['LOW', 'MODERATE', 'HIGH'])}
- Main concerns: {random.choice(['Legal issues', 'Controversy', 'Data breach', 'Negative reviews'])}
- Recommendation: {random.choice(['Monitor closely', 'Immediate action needed', 'Low priority'])}
""",
                'success': True
            }
            
            results.append(finding)
            time.sleep(0.5)  # Simulate processing
        
        return results


# Convenience function
def demo_investigation(person_name: str = "Test Company"):
    """Run a demo investigation - no API keys required!"""
    
    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║          FREE DEMO AGENTIC AI - NO API KEYS NEEDED          ║
║                                                              ║
║  This demonstrates real agentic AI behavior:                ║
║  ✓ Multi-step reasoning                                     ║
║  ✓ Tool selection                                           ║
║  ✓ Planning & execution                                     ║
║  ✓ Realistic findings                                       ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
""")
    
    agent = DemoAgenticAgent()
    report = agent.investigate(person_name)
    
    print("\n" + "="*60)
    print("FINAL REPORT:")
    print("="*60)
    print(report['investigation_report'])
    
    print(f"\n🔧 Tools used: {', '.join(report['tools_used'])}")
    print(f"📊 Reasoning steps: {len(report['reasoning_steps'])}")
    
    return report


if __name__ == "__main__":
    # Run demo
    demo_investigation("Elon Musk")
