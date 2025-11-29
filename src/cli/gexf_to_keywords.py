#!/usr/bin/env python3
"""
Parse SpiderFoot GEXF output and extract misinformation-related keywords.
Generates a prioritized keyword list for crawler orchestrator.
"""
import argparse
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import List, Dict
from collections import Counter


def parse_gexf(gexf_path: str) -> List[Dict[str, str]]:
    """Parse GEXF file and extract nodes with relevant data."""
    tree = ET.parse(gexf_path)
    root = tree.getroot()
    
    # Handle XML namespaces
    ns = {'gexf': 'http://www.gexf.net/1.2draft'}
    
    nodes = []
    for node in root.findall('.//gexf:node', ns):
        node_id = node.get('id', '')
        label = node.get('label', '')
        
        # Extract attributes
        node_type = ''
        entity = ''
        for attvalue in node.findall('.//gexf:attvalue', ns):
            att_for = attvalue.get('for', '')
            value = attvalue.get('value', '')
            if att_for == 'type':
                node_type = value
            elif att_for == 'entity':
                entity = value
        
        nodes.append({
            'id': node_id,
            'label': label,
            'type': node_type,
            'entity': entity
        })
    
    return nodes


def extract_keywords(nodes: List[Dict[str, str]], target_person: str = None) -> List[Dict[str, any]]:
    """Extract and prioritize keywords from parsed nodes."""
    keywords = []
    
    # Risk-related keywords and patterns
    risk_indicators = [
        'scam', 'fraud', 'leaked', 'breach', 'hack', 'stolen', 
        'illegal', 'criminal', 'lawsuit', 'allegation', 'complaint',
        'scandal', 'controversy', 'exposed', 'victim', 'abuse'
    ]
    
    # Priority types from SpiderFoot
    high_priority_types = [
        'EMAILADDR', 'PHONE_NUMBER', 'USERNAME', 'SOCIAL_MEDIA',
        'BREACH', 'DARKNET_MENTION', 'DEFACED', 'MALICIOUS_'
    ]
    
    for node in nodes:
        label = node['label'].lower()
        node_type = node['type']
        
        # Skip if label is too short or generic
        if len(label) < 3:
            continue
            
        # Calculate priority score
        priority = 3  # default
        confidence = 0.5
        
        # Boost priority for high-risk types
        if any(hp in node_type for hp in high_priority_types):
            priority = 1
            confidence = 0.9
        
        # Boost if contains risk indicators
        risk_match = sum(1 for indicator in risk_indicators if indicator in label)
        if risk_match > 0:
            priority = min(1, priority - 1)
            confidence = min(0.95, confidence + (risk_match * 0.1))
        
        # If target person specified, boost keywords containing their name
        if target_person and target_person.lower() in label:
            priority = 1
            confidence = min(0.98, confidence + 0.2)
        
        # Create search keywords
        keyword = node['label']
        if target_person and target_person.lower() not in label.lower():
            keyword = f"{target_person} {label}"
        
        keywords.append({
            'keyword': keyword,
            'confidence': round(confidence, 2),
            'priority': priority,
            'source_type': node_type,
            'original_label': node['label']
        })
    
    # Deduplicate and sort by priority then confidence
    seen = set()
    unique_keywords = []
    for kw in sorted(keywords, key=lambda x: (x['priority'], -x['confidence'])):
        key = kw['keyword'].lower()
        if key not in seen:
            seen.add(key)
            unique_keywords.append(kw)
    
    return unique_keywords


def generate_synthetic_keywords(person_name: str) -> List[Dict[str, any]]:
    """Generate synthetic keywords when no GEXF file available."""
    templates = [
        "{person} scam",
        "{person} fraud",
        "{person} leaked data",
        "{person} breach",
        "{person} criminal",
        "{person} lawsuit",
        "{person} scandal",
        "{person} controversy",
        "{person} hack",
        "{person} stolen"
    ]
    
    keywords = []
    for i, template in enumerate(templates):
        keywords.append({
            'keyword': template.format(person=person_name),
            'confidence': 0.7,
            'priority': (i // 3) + 1,  # 1-4 priority
            'source_type': 'SYNTHETIC',
            'original_label': template
        })
    
    return keywords


def main():
    parser = argparse.ArgumentParser(
        description="Convert SpiderFoot GEXF to prioritized keyword list"
    )
    parser.add_argument(
        '--gexf',
        help='Path to SpiderFoot GEXF file (optional if using --synthetic)'
    )
    parser.add_argument(
        '--person',
        required=True,
        help='Name of person/company to monitor'
    )
    parser.add_argument(
        '--output',
        default='input/processed_keywords.json',
        help='Output JSON path for keywords'
    )
    parser.add_argument(
        '--synthetic',
        action='store_true',
        help='Generate synthetic keywords without GEXF input'
    )
    parser.add_argument(
        '--limit',
        type=int,
        default=50,
        help='Maximum number of keywords to output'
    )
    
    args = parser.parse_args()
    
    if args.synthetic:
        print(f"[+] Generating synthetic keywords for '{args.person}'...")
        keywords = generate_synthetic_keywords(args.person)
    elif args.gexf:
        print(f"[+] Parsing GEXF file: {args.gexf}")
        nodes = parse_gexf(args.gexf)
        print(f"[+] Extracted {len(nodes)} nodes from GEXF")
        keywords = extract_keywords(nodes, args.person)
    else:
        print("[!] Error: Must provide either --gexf or --synthetic")
        return 1
    
    # Limit output
    keywords = keywords[:args.limit]
    
    # Save output
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with output_path.open('w', encoding='utf-8') as f:
        json.dump(keywords, f, indent=2, ensure_ascii=False)
    
    print(f"[✓] Generated {len(keywords)} keywords → {args.output}")
    print(f"[i] Priority 1 keywords: {sum(1 for k in keywords if k['priority'] == 1)}")
    print(f"[i] Priority 2 keywords: {sum(1 for k in keywords if k['priority'] == 2)}")
    print(f"[i] Priority 3+ keywords: {sum(1 for k in keywords if k['priority'] >= 3)}")
    
    return 0


if __name__ == '__main__':
    exit(main())
