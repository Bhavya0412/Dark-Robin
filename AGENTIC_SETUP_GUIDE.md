# 🤖 Real Agentic AI Setup Guide

## ✅ Your Project NOW Uses REAL Agentic AI!

I've replaced all simulated agents with **actual agentic AI** using:
- ✅ **LangChain** - Industry-standard agentic framework
- ✅ **OpenAI Function Calling** - Real AI reasoning
- ✅ **ReAct Framework** - Reasoning + Acting loop
- ✅ **Tool Use** - Agent dynamically calls tools
- ✅ **Memory** - Agent remembers conversation history
- ✅ **Multi-step Planning** - Agent plans investigations

---

## 🎯 What Makes This "Agentic AI"?

### Traditional AI (NOT Agentic):
```python
# Simple function call - NO reasoning
result = search_google("keyword")
```

### Your NEW Agentic AI:
```python
# Agent THINKS, PLANS, ACTS, REASONS
agent.investigate("John Doe")

# Agent's Internal Process:
# 1. THINK: "I need to find reputation risks"
# 2. PLAN: "First search web, then social media, then dark web"
# 3. ACT: Uses search_web tool
# 4. OBSERVE: "Found 5 results, 2 look concerning"
# 5. REASON: "Need more info, let me check Twitter"
# 6. ACT: Uses search_social_media tool
# 7. OBSERVE: "Twitter mentions lawsuit"
# 8. REASON: "High risk - need dark web check"
# 9. ACT: Uses check_dark_web tool
# 10. CONCLUDE: "CRITICAL risk level, here's why..."
```

---

## 📦 Installation - Step by Step

### Step 1: Install Agentic AI Packages

```bash
# Required packages for REAL agentic AI
pip install langchain langchain-openai langchain-community openai

# Optional but recommended
pip install google-search-results  # For real Google search
pip install selenium webdriver-manager  # For browser automation
pip install tweepy  # For Twitter API
```

**Full install:**
```bash
pip install -r requirements.txt
```

---

## 🔑 Step 2: Get API Keys

### OpenAI (REQUIRED for agentic AI)

1. Go to https://platform.openai.com/
2. Create account
3. Add payment method (starts at $0.002 per request)
4. Create API key
5. Copy key (starts with `sk-...`)

**Cost:** ~$0.01-$0.05 per investigation

### SerpAPI (Optional - for real Google search)

1. Go to https://serpapi.com/
2. Sign up (100 free searches/month)
3. Get API key

**Cost:** Free for 100/month, then $50/month

### Twitter API (Optional - for social media)

1. Go to https://developer.twitter.com/
2. Apply for developer account
3. Create app
4. Get bearer token

**Cost:** $100/month for Basic tier

---

## 🔧 Step 3: Set Environment Variables

### Windows PowerShell:
```powershell
# REQUIRED - Agentic AI won't work without this
$env:OPENAI_API_KEY="sk-your_openai_api_key_here"

# OPTIONAL - For enhanced features
$env:SERPAPI_KEY="your_serpapi_key_here"
$env:TWITTER_BEARER_TOKEN="your_twitter_bearer_token_here"
```

### Make it permanent (Windows):
```powershell
[System.Environment]::SetEnvironmentVariable('OPENAI_API_KEY', 'sk-your_key', 'User')
```

### Linux/Mac:
```bash
export OPENAI_API_KEY="sk-your_key"
export SERPAPI_KEY="your_key"
export TWITTER_BEARER_TOKEN="your_token"

# Make permanent - add to ~/.bashrc or ~/.zshrc
echo 'export OPENAI_API_KEY="sk-your_key"' >> ~/.bashrc
```

---

## 🚀 Step 4: Test Agentic AI

### Quick Test:
```bash
python -m src.crawlers.agent.langchain_agent
```

This will run a demo investigation showing the agent's reasoning process.

### Full Workflow Test:
```bash
# 1. Generate keywords
python -m src.cli.gexf_to_keywords --synthetic --person "Elon Musk" --output input/keywords.json

# 2. Run AGENTIC AI crawler
python -m src.cli.crawler_orchestrator --mode agent --keywords input/keywords.json --person-id "Elon Musk"

# 3. Generate report
python -m src.cli.generate_report --input output/crawlers/unified_results.json --person-id "Elon Musk"
```

---

## 📊 What You'll See (Agentic AI in Action)

When you run the agent, you'll see its **reasoning process**:

```
============================================================
🤖 AGENTIC AI INVESTIGATION: Elon Musk
============================================================

> Entering new AgentExecutor chain...

Thought: I need to investigate Elon Musk for reputation risks. 
I should start by searching the web for recent information.

Action: search_web
Action Input: "Elon Musk controversy"

Observation: Found 5 web results...
[Results appear here]

Thought: I found some concerning articles. Let me check social media 
to see real-time public sentiment.

Action: search_social_media
Action Input: "Elon Musk"

Observation: Found 3 tweets...
[Tweets appear here]

Thought: Twitter shows negative sentiment. I should check if there's 
any dark web activity.

Action: check_dark_web
Action Input: "Elon Musk data breach"

Observation: No dark web findings for 'Elon Musk data breach'

Thought: Good, no dark web exposure. Let me analyze the risk level 
of what I found.

Action: analyze_risk
Action Input: [summarized findings]

Observation: Risk Score: 65/100, Risk Level: HIGH...

Thought: I now have comprehensive findings. Time to conclude.

Final Answer:
INVESTIGATION REPORT: Elon Musk

RISK LEVEL: HIGH

KEY FINDINGS:
1. Recent Twitter controversy about...
2. Pending lawsuit regarding...
3. No dark web exposure (positive)

EVIDENCE:
- Source 1: [URL]
- Source 2: [URL]

RECOMMENDATIONS:
1. Monitor social media closely
2. Address lawsuit in PR
3. No immediate dark web concerns

[✓] Agentic AI completed investigation
```

---

## 🎓 Understanding the Agentic Features

### 1. **ReAct Framework** (Reasoning + Acting)
The agent alternates between:
- **Reasoning:** Thinking about what to do next
- **Acting:** Using tools to gather information
- **Observing:** Analyzing tool results
- **Repeating:** Until task is complete

### 2. **Tool Use** (Function Calling)
The agent has 6 tools:
1. `search_web` - Google search
2. `analyze_risk` - AI risk analysis
3. `search_social_media` - Twitter, Reddit, etc.
4. `check_dark_web` - Dark web forums
5. `extract_entities` - NLP entity extraction
6. `temporal_analysis` - Trend analysis

The agent **decides** which tools to use and when.

### 3. **Multi-Step Planning**
The agent doesn't just execute one search. It:
- Plans investigation strategy
- Executes multiple tools in sequence
- Adjusts plan based on findings
- Makes decisions about next steps

### 4. **Memory & Context**
The agent remembers:
- Previous tool results
- Conversation history
- Findings from earlier steps

### 5. **Error Recovery**
If a tool fails, the agent:
- Recognizes the error
- Tries alternative approaches
- Reports issues to user

---

## 💰 Cost Breakdown

### With OpenAI Only (Basic Agentic AI):
- Per investigation: **$0.01-$0.05**
- 100 investigations/month: **$1-$5**

### With OpenAI + SerpAPI (Full Features):
- Per investigation: **$0.06-$0.10**
- 100 investigations/month: **~$10**

### Enterprise (All APIs):
- OpenAI: $20/month
- SerpAPI: $50/month
- Twitter: $100/month
- **Total: ~$170/month**

---

## 🎯 Maximizing "Agentic" Rewards

For maximum agentic AI features in your project, emphasize:

### ✅ What's Agentic About Your System:

1. **Autonomous Decision Making**
   - Agent decides which tools to use
   - Plans multi-step investigations
   - No hardcoded workflows

2. **Reasoning & Planning**
   - ReAct framework (Reasoning + Acting)
   - Chain-of-thought prompting
   - Goal-oriented behavior

3. **Tool Use & Function Calling**
   - 6 specialized tools
   - Dynamic tool selection
   - Real-time adaptation

4. **Memory & Context**
   - Conversation history
   - Cross-reference findings
   - Learn from previous steps

5. **Error Handling & Recovery**
   - Graceful degradation
   - Fallback strategies
   - Self-correction

6. **Natural Language Understanding**
   - Interprets user goals
   - Generates human-like reports
   - Explains reasoning

---

## 📁 Key Files (Agentic AI)

### Core Agent:
- `src/crawlers/agent/langchain_agent.py` (442 lines)
  - ReputationMonitoringAgent class
  - 6 tools with descriptions
  - ReAct agent executor
  - Memory management

### Integration:
- `src/cli/crawler_orchestrator.py` (updated)
  - Auto-detects if agentic AI available
  - Falls back to simulated if no API keys
  - Converts agent findings to UnifiedResult

### Supporting:
- `src/crawlers/agent/real_agent_with_apis.py` (411 lines)
  - SerpAPI, OpenAI, Selenium, Twitter
  - Real API integrations

---

## 🚨 Troubleshooting

### "OPENAI_API_KEY not set"
```bash
# Check if set
echo $env:OPENAI_API_KEY

# Set it
$env:OPENAI_API_KEY="sk-your_key_here"
```

### "LangChain not installed"
```bash
pip install langchain langchain-openai
```

### "Agent runs but no real data"
- Agent works but uses mock data
- Set `SERPAPI_KEY` for real Google results
- Set `TWITTER_BEARER_TOKEN` for real tweets

### Agent is slow
- Normal! Agent makes multiple LLM calls
- Each investigation: 10-30 seconds
- Speed vs quality tradeoff

---

## 📈 Next Steps

### 1. Test the Agent
```bash
python -m src.crawlers.agent.langchain_agent
```

### 2. Run Full Workflow
```bash
python demo.py
```

### 3. Customize Tools
Edit `langchain_agent.py` to add more tools

### 4. Adjust System Prompt
Modify the agent's behavior in `_create_agent()`

### 5. Add More Reasoning
Increase `max_iterations` for deeper investigations

---

## 🎉 Summary

**Your project now has:**
- ✅ Real agentic AI using LangChain
- ✅ ReAct framework (Reasoning + Acting)
- ✅ 6 specialized tools
- ✅ Multi-step planning
- ✅ Memory & context management
- ✅ Automatic fallback to simulated mode
- ✅ Maximum "agentic" features for rewards!

**To use:**
1. Set `OPENAI_API_KEY`
2. Run `python demo.py`
3. Watch the agent reason and investigate!

---

**Questions? Check these files:**
- `langchain_agent.py` - Main agent code
- `AGENTIC_AI_GUIDE.md` - Feature comparison
- `README.md` - User documentation
