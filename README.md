# Dark Robin - Personal Reputation & Misinformation Tracker

A comprehensive system for monitoring personal and corporate reputation across surface web and dark web sources. Automatically discovers, scores, and reports potentially harmful misinformation using both direct crawling and agentic approaches.

## 🎯 Features

- **Dual Crawling Modes**:
  - **Direct Mode**: Custom dark web crawler with Tor support
  - **Agent Mode**: Agentic crawlers for surface web and dark web

- **Risk Scoring Engine**: NLP-based risk analysis with severity classification
- **SpiderFoot Integration**: Parse GEXF output for keyword extraction
- **Comprehensive Reporting**: HTML visualizations and JSON summaries
- **Multi-Source Search**: Dark web forums, search engines, social media, news sites

## 📋 Prerequisites

- Python 3.8+
- (Optional) Tor Browser for direct .onion access
- (Optional) SpiderFoot OSINT tool for reconnaissance

## 🚀 Quick Start

### 1. Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Run setup script to create project structure
python setup.py
```

### 2. Generate Keywords

**Option A: From SpiderFoot GEXF**
```bash
python -m src.cli.gexf_to_keywords \
    --gexf input/spiderfoot_output.gexf \
    --person "John Doe" \
    --output input/processed_keywords.json
```

**Option B: Generate Synthetic Keywords**
```bash
python -m src.cli.gexf_to_keywords \
    --synthetic \
    --person "John Doe" \
    --output input/processed_keywords.json
```

### 3. Run Crawler

**Direct Mode (Dark Web)**
```bash
python -m src.cli.crawler_orchestrator \
    --mode direct \
    --keywords input/processed_keywords.json \
    --person-id "John Doe" \
    --output output/crawlers/unified_results.json
```

**Agent Mode (Surface + Dark Web)**
```bash
python -m src.cli.crawler_orchestrator \
    --mode agent \
    --keywords input/processed_keywords.json \
    --person-id "John Doe" \
    --agent-type both \
    --output output/crawlers/unified_results.json
```

### 4. Generate Report

```bash
python -m src.cli.generate_report \
    --input output/crawlers/unified_results.json \
    --person-id "John Doe" \
    --output-html output/report.html \
    --output-json output/summary.json
```

Open `output/report.html` in your browser to view the visual report.

## 📁 Project Structure

```
Dark_Robinn/
├── setup.py                          # Project setup script
├── requirements.txt                  # Python dependencies
├── README.md                         # This file
│
├── input/                            # Input data
│   └── processed_keywords.json       # Generated keywords
│
├── output/                           # Output results
│   ├── crawlers/
│   │   └── unified_results.json      # Crawler findings
│   ├── report.html                   # Visual HTML report
│   └── summary.json                  # JSON summary
│
└── src/
    ├── cli/                          # Command-line tools
    │   ├── gexf_to_keywords.py       # Keyword extraction
    │   ├── crawler_orchestrator.py   # Main crawler
    │   └── generate_report.py        # Report generator
    │
    ├── crawlers/
    │   ├── direct/                   # Direct crawlers
    │   │   ├── darkweb_crawler.py    # Dark web implementation
    │   │   └── custom_crawler_adapter.py
    │   └── agent/                    # Agentic crawlers
    │       ├── surface_web_agent.py  # Surface web agent
    │       └── agent_orchestrator.py # Agent coordinator
    │
    └── data_pipeline/
        ├── schemas.py                # Data schemas
        └── risk_scorer.py            # Risk scoring engine
```

## 🔧 Configuration

### Tor Setup (Optional for Direct .onion Access)

1. Install Tor Browser or Tor service
2. Ensure Tor SOCKS proxy is running on `127.0.0.1:9050`
3. The crawler will automatically detect and use Tor when available

### Risk Scoring

The risk scorer analyzes content based on:
- **Keyword Severity**: Critical (0.9), High (0.6), Moderate (0.5)
- **Context Patterns**: Financial fraud, personal data, legal issues
- **Recency**: Newer findings scored higher
- **Source Credibility**: News sites, dark web, social media
- **Evidence Type**: Screenshots, archives, documents

Risk Levels:
- **CRITICAL** (0.75-1.0): Immediate attention required
- **HIGH** (0.6-0.75): Significant threat
- **MODERATE** (0.4-0.6): Monitor closely
- **LOW** (<0.4): Informational

## 📊 Output Formats

### unified_results.json
```json
[
  {
    "person_id": "John Doe",
    "misinfo_keyword": "John Doe scam",
    "source": "direct",
    "url": "http://xyz123.onion/thread/1234",
    "title": "Discussion about John Doe",
    "author": "user_123",
    "post_date": "2025-11-20T10:30:00",
    "content_snippet": "Found mention on dark web forum",
    "risk_score": 0.85,
    "evidence_type": "text_only"
  }
]
```

### summary.json
```json
{
  "person_id": "John Doe",
  "total_findings": 50,
  "risk_summary": {
    "critical": 5,
    "high": 12,
    "moderate": 18,
    "low": 15
  },
  "recommendations": [
    "URGENT: 5 critical findings require immediate attention"
  ]
}
```

## 🎨 Use Cases

1. **Personal Reputation Monitoring**: Track mentions of your name online
2. **Corporate Brand Protection**: Monitor company reputation
3. **Executive Protection**: Safeguard C-suite from misinformation
4. **Legal Due Diligence**: Discover potential liabilities
5. **Cybersecurity Assessment**: Identify data breach exposure

## ⚙️ Advanced Usage

### Custom Keyword Lists

Create `input/custom_keywords.json`:
```json
[
  {
    "keyword": "John Doe fraud",
    "confidence": 0.9,
    "priority": 1,
    "source_type": "MANUAL",
    "original_label": "fraud"
  }
]
```

### Automated Monitoring

```bash
# Create a monitoring script
#!/bin/bash
while true; do
    python -m src.cli.crawler_orchestrator --mode both ...
    python -m src.cli.generate_report ...
    sleep 86400  # Run daily
done
```

## 🛡️ Ethical & Legal Considerations

**IMPORTANT**: This tool is for legitimate reputation monitoring and cybersecurity purposes only.

- ✅ Monitor your own reputation
- ✅ Protect your organization from misinformation
- ✅ Identify security vulnerabilities
- ❌ Do NOT use for harassment or stalking
- ❌ Do NOT violate privacy laws
- ❌ Do NOT access systems without authorization

Always comply with local laws and regulations.

## 🐛 Troubleshooting

### "No results found"
- Check keyword relevance
- Verify internet connection
- Try both direct and agent modes

### "Tor connection failed"
- Ensure Tor is running on port 9050
- Test with Tor Browser first
- Use non-Tor mode if needed

### "Import errors"
- Run `pip install -r requirements.txt`
- Check Python version (3.8+ required)

## 📈 Future Enhancements

- Real-time monitoring dashboard
- Email/SMS alerting for critical findings
- ML-based risk prediction
- Screenshot capture support
- Integration with more OSINT tools
- API for programmatic access

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- Enhanced web scraping with BeautifulSoup/Selenium
- Better Tor integration with stem library
- Machine learning risk models
- Additional data sources

## 📄 License

This project is provided as-is for educational and legitimate security purposes.

## 🔗 Related Tools

- [SpiderFoot](https://github.com/smicallef/spiderfoot) - OSINT automation
- [TheHarvester](https://github.com/laramies/theHarvester) - OSINT gathering
- [Maltego](https://www.maltego.com/) - Link analysis
- [Tor Project](https://www.torproject.org/) - Anonymous browsing

## 📧 Support

For questions or issues, please:
1. Check the documentation above
2. Review example workflows in `/examples`
3. Open an issue on GitHub (if applicable)

---

**Built with Python 🐍 | Powered by OSINT 🔍 | Secured with Tor 🧅**
