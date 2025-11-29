# 🚀 Dark Robin - Quick Start Guide

## ⚡ Fastest Way to Get Started

### Windows Users
```bash
# Double-click this file:
quickstart.bat
```

### Manual Start
```bash
# 1. Install
pip install -r requirements.txt

# 2. Run Demo
python demo.py
```

That's it! The demo will:
- ✅ Generate keywords for monitoring
- ✅ Run both crawler modes
- ✅ Generate HTML and JSON reports
- ✅ Show you the complete workflow

## 📊 View Your Results

After running, open these files:
- `output/direct_report.html` - Dark web findings report
- `output/agent_report.html` - Combined surface + dark web report
- `output/*.json` - Raw data for further analysis

## 🎯 Monitor Someone Specific

```bash
# Step 1: Generate keywords for your target
python -m src.cli.gexf_to_keywords \
    --synthetic \
    --person "Jane Smith" \
    --output input/keywords.json

# Step 2: Run crawler
python -m src.cli.crawler_orchestrator \
    --mode agent \
    --keywords input/keywords.json \
    --person-id "Jane Smith" \
    --agent-type both \
    --output output/crawlers/results.json

# Step 3: Generate report
python -m src.cli.generate_report \
    --input output/crawlers/results.json \
    --person-id "Jane Smith" \
    --output-html output/report.html
```

## 🔧 Common Commands

### Direct Mode (Dark Web Only)
```bash
python -m src.cli.crawler_orchestrator \
    --mode direct \
    --keywords input/processed_keywords.json \
    --person-id "Your Name"
```

### Agent Mode (Surface + Dark Web)
```bash
python -m src.cli.crawler_orchestrator \
    --mode agent \
    --keywords input/processed_keywords.json \
    --person-id "Your Name" \
    --agent-type both
```

### Generate Custom Keywords
```bash
python -m src.cli.gexf_to_keywords \
    --synthetic \
    --person "Your Name" \
    --limit 20 \
    --output input/custom_keywords.json
```

## 💡 Pro Tips

1. **Run regularly**: Set up a scheduled task to monitor continuously
2. **Check critical findings first**: Sort by risk score in reports
3. **Customize keywords**: Edit `input/processed_keywords.json` manually
4. **Use Tor for real .onion access**: Start Tor on port 9050
5. **Export to Excel**: Convert JSON to CSV/Excel for analysis

## 🆘 Troubleshooting

### "Module not found" error
```bash
pip install -r requirements.txt
```

### "No results found"
- Check keywords are relevant
- Try both `direct` and `agent` modes
- Verify internet connection

### Want real Tor access?
1. Install Tor Browser
2. Ensure Tor runs on `127.0.0.1:9050`
3. Crawler will auto-detect and use it

## 📚 Learn More

- **Full Documentation**: See `README.md`
- **Architecture**: See `PROJECT_SUMMARY.md`
- **Source Code**: All files are in `src/` with docstrings

## 🎯 Use Cases

- ✅ Personal reputation monitoring
- ✅ Brand protection
- ✅ Executive protection
- ✅ Cybersecurity threat detection
- ✅ Legal due diligence

## ⚖️ Legal & Ethical

This tool is for **legitimate** monitoring only:
- ✅ Monitor yourself or your organization
- ✅ Detect security threats
- ✅ Identify misinformation
- ❌ Do NOT use for harassment
- ❌ Do NOT violate privacy laws

## 📞 Need Help?

1. Check `README.md` for detailed instructions
2. Review `demo.py` for example workflow
3. Read inline code comments for technical details

---

**Built with Python 🐍 | Powered by OSINT 🔍**
