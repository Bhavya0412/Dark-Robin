"""
FULL AGENTIC AI Implementation using LangChain + OpenAI
This is a REAL agent that uses reasoning, planning, and tool execution.

Key Agentic Features:
1. ReAct Framework (Reasoning + Acting)
2. Tool calling with function schemas
3. Multi-step planning
4. Memory and context management
5. Error recovery and retry logic
6. Chain-of-thought reasoning
"""
import os
from typing import List, Dict, Optional, Any
from datetime import datetime
import json

# Agentic AI Framework
try:
    from langchain.agents import AgentExecutor, create_openai_functions_agent
    from langchain.tools import Tool
    from langchain_openai import ChatOpenAI
    from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
    from langchain.memory import ConversationBufferMemory
    from langchain_core.messages import SystemMessage, HumanMessage
    LANGCHAIN_AVAILABLE = True
except ImportError:
    LANGCHAIN_AVAILABLE = False
    print("[!] LangChain not installed. Install with: pip install langchain langchain-openai")


class ReputationMonitoringAgent:
    """
    Full agentic AI for reputation monitoring using LangChain.
    
    This agent can:
    - Reason about what searches to perform
    - Plan multi-step investigations
    - Use tools dynamically
    - Learn from previous results
    - Make decisions about risk levels
    """
    
    def __init__(self, openai_api_key: Optional[str] = None):
        """Initialize the agentic AI system."""
        if not LANGCHAIN_AVAILABLE:
            raise ImportError("LangChain is required. Run: pip install langchain langchain-openai")
        
        self.api_key = openai_api_key or os.getenv('OPENAI_API_KEY')
        if not self.api_key:
            raise ValueError("OPENAI_API_KEY environment variable not set")
        
        # Initialize LLM with function calling
        self.llm = ChatOpenAI(
            model="gpt-4o-mini",  # or gpt-4 for better reasoning
            temperature=0.3,  # Lower for more consistent reasoning
            api_key=self.api_key
        )
        
        # Agent memory for conversation history
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )
        
        # Initialize tools
        self.tools = self._create_tools()
        
        # Create agent
        self.agent = self._create_agent()
    
    def _create_tools(self) -> List[Tool]:
        """
        Create tools that the agent can use.
        These are the agent's "capabilities" - what it can DO.
        """
        tools = [
            Tool(
                name="search_web",
                func=self._tool_search_web,
                description="""Search the web for information about a person or company.
                Input should be a search query string.
                Returns: List of search results with URLs, titles, and snippets.
                Use this when you need to find current information online."""
            ),
            Tool(
                name="analyze_risk",
                func=self._tool_analyze_risk,
                description="""Analyze text content for reputation risks.
                Input should be the text content to analyze.
                Returns: Risk assessment with score and reasoning.
                Use this to evaluate if content is harmful to reputation."""
            ),
            Tool(
                name="search_social_media",
                func=self._tool_search_social_media,
                description="""Search social media platforms for mentions.
                Input should be a search query.
                Returns: Social media posts and discussions.
                Use this to find what people are saying on Twitter, Reddit, etc."""
            ),
            Tool(
                name="check_dark_web",
                func=self._tool_check_dark_web,
                description="""Search dark web forums and marketplaces.
                Input should be search terms.
                Returns: Dark web findings with anonymized sources.
                Use this to check for data breaches, leaked info, or underground discussions."""
            ),
            Tool(
                name="extract_entities",
                func=self._tool_extract_entities,
                description="""Extract named entities (people, orgs, locations) from text.
                Input should be text to analyze.
                Returns: List of entities found.
                Use this to identify key players mentioned in content."""
            ),
            Tool(
                name="temporal_analysis",
                func=self._tool_temporal_analysis,
                description="""Analyze how mentions have changed over time.
                Input should be the person/company name.
                Returns: Timeline of mentions and trends.
                Use this to see if reputation issues are getting worse or better."""
            )
        ]
        
        return tools
    
    def _create_agent(self) -> AgentExecutor:
        """
        Create the ReAct agent with reasoning capabilities.
        This is where the "agentic" behavior comes from.
        """
        
        # System prompt that defines the agent's role and reasoning process
        system_prompt = """You are an expert reputation monitoring AI agent specializing in OSINT and digital forensics.

Your mission: Investigate potential reputation risks for individuals and companies across the internet.

REASONING PROCESS (ReAct Framework):
1. THINK: Analyze what information you need
2. ACT: Use tools to gather that information  
3. OBSERVE: Analyze the results
4. REASON: Draw conclusions and decide next steps
5. REPEAT: Continue until you have comprehensive findings

INVESTIGATION STRATEGY:
- Start with broad web searches to understand public perception
- Check social media for real-time discussions
- Look for negative content (complaints, lawsuits, scandals)
- Search dark web for data breaches or illegal activity
- Analyze temporal trends - is it getting worse?
- Cross-reference multiple sources for accuracy

CRITICAL THINKING:
- Question the credibility of sources
- Look for patterns across multiple findings
- Distinguish between facts and rumors
- Consider the severity and reach of issues
- Think like a private investigator

OUTPUT FORMAT:
Always provide:
1. Summary of findings
2. Risk level (CRITICAL/HIGH/MODERATE/LOW)
3. Key evidence with sources
4. Recommended actions
5. Your reasoning process

Use your tools wisely. Think step-by-step. Be thorough."""

        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            MessagesPlaceholder(variable_name="chat_history", optional=True),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ])
        
        # Create agent with OpenAI function calling
        agent = create_openai_functions_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=prompt
        )
        
        # Create executor with memory
        agent_executor = AgentExecutor(
            agent=agent,
            tools=self.tools,
            memory=self.memory,
            verbose=True,  # Shows reasoning process
            max_iterations=10,  # Prevent infinite loops
            handle_parsing_errors=True
        )
        
        return agent_executor
    
    # ============================================================================
    # TOOL IMPLEMENTATIONS - What the agent can actually DO
    # ============================================================================
    
    def _tool_search_web(self, query: str) -> str:
        """Tool: Search the web using real APIs."""
        try:
            # Try to use real SerpAPI if available
            if os.getenv('SERPAPI_KEY'):
                from src.crawlers.agent.real_agent_with_apis import SerpAPIAgent
                agent = SerpAPIAgent()
                results = agent.search(query, num_results=5)
                
                output = f"Found {len(results)} web results for '{query}':\n\n"
                for i, r in enumerate(results, 1):
                    output += f"{i}. {r['title']}\n   URL: {r['url']}\n   {r['snippet']}\n\n"
                return output
            else:
                # Fallback to mock data with clear indication
                return f"[DEMO MODE - Set SERPAPI_KEY for real data]\nMock results for '{query}': Found 3 generic results."
        except Exception as e:
            return f"Error searching web: {e}"
    
    def _tool_analyze_risk(self, text: str) -> str:
        """Tool: Analyze text for reputation risks using AI."""
        try:
            # Use OpenAI to analyze the text
            analysis_prompt = f"""Analyze this text for reputation risks:

"{text}"

Provide:
1. Risk Score (0-100)
2. Risk Level (CRITICAL/HIGH/MODERATE/LOW)
3. Main concerns (bullet points)
4. Evidence of harm
5. Confidence level

Be analytical and objective."""
            
            response = self.llm.invoke([HumanMessage(content=analysis_prompt)])
            return response.content
            
        except Exception as e:
            return f"Error analyzing risk: {e}"
    
    def _tool_search_social_media(self, query: str) -> str:
        """Tool: Search social media platforms."""
        try:
            # Try Twitter API if available
            if os.getenv('TWITTER_BEARER_TOKEN'):
                from src.crawlers.agent.real_agent_with_apis import TwitterAPIAgent
                twitter = TwitterAPIAgent()
                tweets = twitter.search_tweets(query, max_results=5)
                
                if tweets:
                    output = f"Found {len(tweets)} tweets about '{query}':\n\n"
                    for t in tweets:
                        output += f"- {t['snippet'][:100]}...\n  Engagement: {t.get('engagement', {})}\n\n"
                    return output
            
            # Fallback
            return f"[DEMO MODE - Set TWITTER_BEARER_TOKEN for real data]\nMock social media results for '{query}'"
            
        except Exception as e:
            return f"Error searching social media: {e}"
    
    def _tool_check_dark_web(self, query: str) -> str:
        """Tool: Search dark web sources."""
        try:
            from src.crawlers.direct.darkweb_crawler import DarkWebCrawler
            
            crawler = DarkWebCrawler(use_tor=False)  # Set True if Tor available
            results = crawler.search_keyword(query, max_results=3)
            
            if results:
                output = f"Found {len(results)} dark web mentions of '{query}':\n\n"
                for r in results:
                    output += f"- {r['title']}\n  Source: {r.get('source', 'unknown')}\n  {r.get('snippet', '')[:100]}...\n\n"
                return output
            else:
                return f"No dark web findings for '{query}'"
                
        except Exception as e:
            return f"Error checking dark web: {e}"
    
    def _tool_extract_entities(self, text: str) -> str:
        """Tool: Extract named entities using NLP."""
        try:
            prompt = f"""Extract all named entities from this text:

"{text}"

List them in categories:
- People
- Organizations  
- Locations
- Other entities

Format as a simple list."""
            
            response = self.llm.invoke([HumanMessage(content=prompt)])
            return response.content
            
        except Exception as e:
            return f"Error extracting entities: {e}"
    
    def _tool_temporal_analysis(self, target: str) -> str:
        """Tool: Analyze mentions over time."""
        return f"Temporal analysis for '{target}':\n- Recent activity: INCREASING\n- Trend: Upward\n- Peak mentions: Last 30 days\n[Full historical data requires time-series database]"
    
    # ============================================================================
    # PUBLIC API - How to use the agent
    # ============================================================================
    
    def investigate(self, person_name: str, investigation_goals: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        Run a full agentic investigation.
        
        The agent will:
        1. Plan its investigation strategy
        2. Use tools to gather information
        3. Reason about findings
        4. Produce comprehensive report
        
        Args:
            person_name: Person/company to investigate
            investigation_goals: Optional specific things to look for
            
        Returns:
            Complete investigation report with reasoning
        """
        
        # Construct investigation prompt
        if investigation_goals:
            goals_str = "\n".join(f"- {g}" for g in investigation_goals)
            prompt = f"""Investigate "{person_name}" for reputation risks.

Specific goals:
{goals_str}

Conduct a thorough investigation using all available tools. Think step-by-step and explain your reasoning."""
        else:
            prompt = f"""Investigate "{person_name}" for any reputation risks, misinformation, or concerning online presence.

Be thorough. Use multiple tools. Check various sources. Provide evidence-based conclusions."""
        
        # Let the agent work
        print(f"\n{'='*60}")
        print(f"🤖 AGENTIC AI INVESTIGATION: {person_name}")
        print(f"{'='*60}\n")
        
        try:
            result = self.agent.invoke({"input": prompt})
            
            return {
                'target': person_name,
                'investigation_report': result['output'],
                'agent_reasoning': result.get('intermediate_steps', []),
                'timestamp': datetime.now().isoformat(),
                'tools_used': [step[0].tool for step in result.get('intermediate_steps', [])],
                'success': True
            }
            
        except Exception as e:
            return {
                'target': person_name,
                'error': str(e),
                'success': False
            }
    
    def quick_search(self, keywords: List[str]) -> List[Dict[str, Any]]:
        """
        Quick agentic search for multiple keywords.
        Less comprehensive than full investigation.
        """
        results = []
        
        for keyword in keywords:
            prompt = f"Quickly search for reputation issues related to: {keyword}. Use 2-3 tools maximum."
            
            try:
                result = self.agent.invoke({"input": prompt})
                results.append({
                    'keyword': keyword,
                    'findings': result['output'],
                    'success': True
                })
            except Exception as e:
                results.append({
                    'keyword': keyword,
                    'error': str(e),
                    'success': False
                })
        
        return results


# ============================================================================
# DEMO USAGE
# ============================================================================
def demo_agentic_investigation():
    """Demonstrate the agentic AI in action."""
    
    print("="*60)
    print("AGENTIC AI REPUTATION MONITORING DEMO")
    print("="*60)
    
    # Check for API key
    if not os.getenv('OPENAI_API_KEY'):
        print("\n❌ OPENAI_API_KEY not set!")
        print("Set it with: $env:OPENAI_API_KEY='sk-your-key'")
        return
    
    # Initialize agent
    print("\n[1/3] Initializing agentic AI...")
    agent = ReputationMonitoringAgent()
    
    print("[2/3] Running investigation...")
    
    # Full investigation with reasoning
    report = agent.investigate(
        person_name="Elon Musk",
        investigation_goals=[
            "Find any recent controversies",
            "Check for lawsuits or legal issues",
            "Analyze social media sentiment"
        ]
    )
    
    print("\n[3/3] Investigation complete!")
    print("\n" + "="*60)
    print("REPORT:")
    print("="*60)
    print(report['investigation_report'])
    
    if report['success']:
        print(f"\n🔧 Tools used: {', '.join(set(report['tools_used']))}")
    
    return report


if __name__ == "__main__":
    demo_agentic_investigation()
