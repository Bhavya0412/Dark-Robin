#!/usr/bin/env python3
"""
Generate HTML and JSON reports from unified crawler results.
Includes risk visualizations and actionable insights.
"""
import argparse
import json
from pathlib import Path
from datetime import datetime
from collections import Counter
from typing import List, Dict


def load_results(results_path: str) -> List[Dict]:
    """Load unified results from JSON."""
    with open(results_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def generate_html_report(results: List[Dict], person_id: str, output_path: str):
    """Generate an HTML report with visualizations."""
    
    # Statistics
    total_results = len(results)
    risk_levels = Counter(r.get('risk_score', 0) for r in results)
    
    critical_count = sum(1 for r in results if r.get('risk_score', 0) >= 0.75)
    high_count = sum(1 for r in results if 0.6 <= r.get('risk_score', 0) < 0.75)
    moderate_count = sum(1 for r in results if 0.4 <= r.get('risk_score', 0) < 0.6)
    low_count = sum(1 for r in results if r.get('risk_score', 0) < 0.4)
    
    sources = Counter(r.get('source', 'unknown') for r in results)
    
    # Top keywords
    keywords = Counter(r.get('misinfo_keyword', 'unknown') for r in results)
    top_keywords = keywords.most_common(10)
    
    # HTML template
    html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Reputation Monitor Report - {person_id}</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background-color: #f5f5f5;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }}
        h2 {{
            color: #34495e;
            margin-top: 30px;
        }}
        .stats {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin: 20px 0;
        }}
        .stat-card {{
            background: #ecf0f1;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
        }}
        .stat-value {{
            font-size: 2em;
            font-weight: bold;
            color: #2c3e50;
        }}
        .stat-label {{
            color: #7f8c8d;
            margin-top: 5px;
        }}
        .risk-critical {{
            background-color: #e74c3c;
            color: white;
        }}
        .risk-high {{
            background-color: #e67e22;
            color: white;
        }}
        .risk-moderate {{
            background-color: #f39c12;
            color: white;
        }}
        .risk-low {{
            background-color: #27ae60;
            color: white;
        }}
        .result-item {{
            background: #f8f9fa;
            padding: 15px;
            margin: 10px 0;
            border-left: 4px solid #3498db;
            border-radius: 4px;
        }}
        .result-item.critical {{
            border-left-color: #e74c3c;
        }}
        .result-item.high {{
            border-left-color: #e67e22;
        }}
        .result-item.moderate {{
            border-left-color: #f39c12;
        }}
        .result-title {{
            font-weight: bold;
            font-size: 1.1em;
            margin-bottom: 5px;
        }}
        .result-url {{
            color: #3498db;
            text-decoration: none;
            font-size: 0.9em;
        }}
        .result-snippet {{
            margin: 10px 0;
            color: #555;
        }}
        .risk-badge {{
            display: inline-block;
            padding: 5px 10px;
            border-radius: 3px;
            font-size: 0.85em;
            font-weight: bold;
        }}
        .metadata {{
            font-size: 0.85em;
            color: #7f8c8d;
            margin-top: 10px;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }}
        th, td {{
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #ddd;
        }}
        th {{
            background-color: #3498db;
            color: white;
        }}
        .timestamp {{
            color: #95a5a6;
            font-size: 0.9em;
            margin-top: 20px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🔍 Reputation Monitor Report</h1>
        <p><strong>Subject:</strong> {person_id}</p>
        <p class="timestamp">Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        
        <h2>📊 Summary Statistics</h2>
        <div class="stats">
            <div class="stat-card">
                <div class="stat-value">{total_results}</div>
                <div class="stat-label">Total Findings</div>
            </div>
            <div class="stat-card risk-critical">
                <div class="stat-value">{critical_count}</div>
                <div class="stat-label">Critical Risk</div>
            </div>
            <div class="stat-card risk-high">
                <div class="stat-value">{high_count}</div>
                <div class="stat-label">High Risk</div>
            </div>
            <div class="stat-card risk-moderate">
                <div class="stat-value">{moderate_count}</div>
                <div class="stat-label">Moderate Risk</div>
            </div>
            <div class="stat-card risk-low">
                <div class="stat-value">{low_count}</div>
                <div class="stat-label">Low Risk</div>
            </div>
        </div>
        
        <h2>🎯 Top Keywords</h2>
        <table>
            <tr>
                <th>Keyword</th>
                <th>Occurrences</th>
            </tr>
"""
    
    for keyword, count in top_keywords:
        html += f"""            <tr>
                <td>{keyword}</td>
                <td>{count}</td>
            </tr>
"""
    
    html += """        </table>
        
        <h2>⚠️ Critical & High Risk Findings</h2>
"""
    
    # Show high-risk findings first
    high_risk_results = [r for r in results if r.get('risk_score', 0) >= 0.6]
    high_risk_results.sort(key=lambda x: x.get('risk_score', 0), reverse=True)
    
    if high_risk_results:
        for result in high_risk_results[:20]:  # Top 20
            risk_score = result.get('risk_score', 0)
            risk_class = 'critical' if risk_score >= 0.75 else 'high'
            risk_label = 'CRITICAL' if risk_score >= 0.75 else 'HIGH'
            
            html += f"""        <div class="result-item {risk_class}">
            <div class="result-title">
                {result.get('title', 'Untitled')}
                <span class="risk-badge risk-{risk_class}">{risk_label} ({risk_score:.2f})</span>
            </div>
            <a href="{result.get('url', '#')}" class="result-url" target="_blank">{result.get('url', 'No URL')}</a>
            <div class="result-snippet">{result.get('content_snippet', 'No snippet available')}</div>
            <div class="metadata">
                Source: {result.get('source', 'unknown')} | 
                Keyword: {result.get('misinfo_keyword', 'unknown')} |
                Author: {result.get('author', 'unknown')}
            </div>
        </div>
"""
    else:
        html += "        <p>No high-risk findings detected.</p>\n"
    
    html += """        
        <h2>📋 All Findings</h2>
"""
    
    # All results
    for result in results:
        risk_score = result.get('risk_score', 0)
        if risk_score >= 0.75:
            risk_class = 'critical'
            risk_label = 'CRITICAL'
        elif risk_score >= 0.6:
            risk_class = 'high'
            risk_label = 'HIGH'
        elif risk_score >= 0.4:
            risk_class = 'moderate'
            risk_label = 'MODERATE'
        else:
            risk_class = 'low'
            risk_label = 'LOW'
        
        html += f"""        <div class="result-item {risk_class}">
            <div class="result-title">
                {result.get('title', 'Untitled')}
                <span class="risk-badge risk-{risk_class}">{risk_label} ({risk_score:.2f})</span>
            </div>
            <a href="{result.get('url', '#')}" class="result-url" target="_blank">{result.get('url', 'No URL')}</a>
            <div class="result-snippet">{result.get('content_snippet', 'No snippet available')}</div>
            <div class="metadata">
                Source: {result.get('source', 'unknown')} | 
                Keyword: {result.get('misinfo_keyword', 'unknown')} |
                Author: {result.get('author', 'unknown')}
            </div>
        </div>
"""
    
    html += """    </div>
</body>
</html>"""
    
    # Write HTML
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f"[✓] HTML report generated: {output_path}")


def generate_summary_json(results: List[Dict], person_id: str, output_path: str):
    """Generate a summary JSON report."""
    critical_findings = [r for r in results if r.get('risk_score', 0) >= 0.75]
    high_findings = [r for r in results if 0.6 <= r.get('risk_score', 0) < 0.75]
    
    summary = {
        'person_id': person_id,
        'generated_at': datetime.now().isoformat(),
        'total_findings': len(results),
        'risk_summary': {
            'critical': len(critical_findings),
            'high': len(high_findings),
            'moderate': sum(1 for r in results if 0.4 <= r.get('risk_score', 0) < 0.6),
            'low': sum(1 for r in results if r.get('risk_score', 0) < 0.4)
        },
        'top_keywords': dict(Counter(r.get('misinfo_keyword', 'unknown') for r in results).most_common(10)),
        'sources': dict(Counter(r.get('source', 'unknown') for r in results)),
        'critical_findings': critical_findings[:10],
        'recommendations': generate_recommendations(results)
    }
    
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
    
    print(f"[✓] Summary JSON generated: {output_path}")


def generate_recommendations(results: List[Dict]) -> List[str]:
    """Generate actionable recommendations based on findings."""
    recommendations = []
    
    critical_count = sum(1 for r in results if r.get('risk_score', 0) >= 0.75)
    
    if critical_count > 0:
        recommendations.append(f"URGENT: {critical_count} critical findings require immediate attention")
        recommendations.append("Consider legal consultation for defamation or misinformation claims")
    
    dark_web_count = sum(1 for r in results if '.onion' in r.get('url', ''))
    if dark_web_count > 5:
        recommendations.append(f"Dark web exposure detected ({dark_web_count} findings) - consider cybersecurity assessment")
    
    if len(results) > 50:
        recommendations.append("High volume of mentions detected - consider reputation management service")
    
    return recommendations if recommendations else ["No immediate action required based on current findings"]


def main():
    parser = argparse.ArgumentParser(description="Generate reports from crawler results")
    parser.add_argument('--input', required=True, help='Path to unified_results.json')
    parser.add_argument('--person-id', required=True, help='Person/company ID')
    parser.add_argument('--output-html', default='output/report.html', help='Output HTML path')
    parser.add_argument('--output-json', default='output/summary.json', help='Output JSON summary path')
    
    args = parser.parse_args()
    
    print(f"[+] Loading results from {args.input}")
    results = load_results(args.input)
    
    print(f"[+] Generating reports for {len(results)} findings...")
    generate_html_report(results, args.person_id, args.output_html)
    generate_summary_json(results, args.person_id, args.output_json)
    
    print("[✓] Report generation complete!")


if __name__ == '__main__':
    main()
