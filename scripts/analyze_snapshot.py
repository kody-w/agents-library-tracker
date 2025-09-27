#!/usr/bin/env python3
"""Analyze agent library snapshot and detect changes"""

import pandas as pd
import json
import sys
import os
from datetime import datetime
from pathlib import Path

def load_csv_safely(filepath):
    """Load CSV with error handling"""
    try:
        return pd.read_csv(filepath)
    except Exception as e:
        print(f"Error loading {filepath}: {e}")
        return pd.DataFrame()

def analyze_snapshot(csv_path):
    """Analyze current snapshot"""
    df = load_csv_safely(csv_path)
    
    if df.empty:
        return None
    
    analysis = {
        'timestamp': datetime.now().isoformat(),
        'total_agents': len(df),
        'metrics': {
            'industries': df['Industry'].nunique() if 'Industry' in df.columns else 0,
            'agent_types': df['Agent Type'].nunique() if 'Agent Type' in df.columns else 0,
            'functions': df['Function'].nunique() if 'Function' in df.columns else 0,
            'with_demos': df['Demo'].notna().sum() if 'Demo' in df.columns else 0,
            'with_onepagers': df['One-Pager'].notna().sum() if 'One-Pager' in df.columns else 0,
            'with_sources': df['Source'].notna().sum() if 'Source' in df.columns else 0,
        },
        'distributions': {}
    }
    
    # Industry distribution
    if 'Industry' in df.columns:
        industry_dist = df['Industry'].value_counts().head(10).to_dict()
        analysis['distributions']['industries'] = industry_dist
    
    # Agent type distribution
    if 'Agent Type' in df.columns:
        type_dist = df['Agent Type'].value_counts().head(10).to_dict()
        analysis['distributions']['agent_types'] = type_dist
    
    # Function distribution
    if 'Function' in df.columns:
        func_dist = df['Function'].value_counts().head(10).to_dict()
        analysis['distributions']['functions'] = func_dist
    
    # Find previous snapshot for comparison
    snapshots_dir = Path('data/snapshots')
    if snapshots_dir.exists():
        snapshots = sorted(snapshots_dir.glob('snapshot_*.csv'))
        if len(snapshots) > 1:
            prev_snapshot = snapshots[-2]  # Second to last
            prev_df = load_csv_safely(prev_snapshot)
            
            if not prev_df.empty:
                # Calculate changes
                analysis['changes'] = {
                    'total_change': len(df) - len(prev_df),
                    'growth_rate': ((len(df) - len(prev_df)) / len(prev_df) * 100) if len(prev_df) > 0 else 0
                }
                
                # Find new agents
                if 'Name' in df.columns and 'Name' in prev_df.columns:
                    new_agents = set(df['Name']) - set(prev_df['Name'])
                    removed_agents = set(prev_df['Name']) - set(df['Name'])
                    
                    analysis['changes']['new_agents'] = list(new_agents)[:10]  # Top 10
                    analysis['changes']['removed_agents'] = list(removed_agents)[:10]
                    analysis['changes']['new_count'] = len(new_agents)
                    analysis['changes']['removed_count'] = len(removed_agents)
    
    return analysis

def save_analysis(analysis, output_path='data/reports/latest_analysis.json'):
    """Save analysis results"""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w') as f:
        json.dump(analysis, f, indent=2)
    print(f"Analysis saved to {output_path}")

def update_changelog(analysis):
    """Update CHANGELOG.md with latest changes"""
    if not analysis or 'changes' not in analysis:
        return
    
    changelog_entry = f"\n## {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
    
    changes = analysis['changes']
    changelog_entry += f"- **Total Agents**: {analysis['total_agents']} "
    changelog_entry += f"({changes['total_change']:+d} change, {changes['growth_rate']:+.1f}%)\n"
    
    if changes.get('new_count', 0) > 0:
        changelog_entry += f"- **New Agents Added**: {changes['new_count']}\n"
        for agent in changes.get('new_agents', [])[:5]:
            changelog_entry += f"  - {agent}\n"
    
    if changes.get('removed_count', 0) > 0:
        changelog_entry += f"- **Agents Removed**: {changes['removed_count']}\n"
    
    changelog_entry += f"- **Industries Covered**: {analysis['metrics']['industries']}\n"
    changelog_entry += f"- **Agent Types**: {analysis['metrics']['agent_types']}\n"
    changelog_entry += "\n---\n"
    
    # Prepend to changelog
    try:
        with open('CHANGELOG.md', 'r') as f:
            existing = f.read()
    except:
        existing = "# Changelog\n\nAll notable changes to the agents library are documented here.\n\n---\n"
    
    with open('CHANGELOG.md', 'w') as f:
        if not existing.startswith("# Changelog"):
            f.write("# Changelog\n\nAll notable changes to the agents library are documented here.\n\n---\n")
        f.write(changelog_entry)
        if existing.startswith("# Changelog"):
            # Skip the header and write the rest
            lines = existing.split('\n')
            for i, line in enumerate(lines):
                if line.startswith('---') and i > 0:
                    f.write('\n'.join(lines[i+1:]))
                    break

def main():
    if len(sys.argv) > 1:
        csv_path = sys.argv[1]
    else:
        csv_path = 'agents-library.csv'
    
    print(f"Analyzing {csv_path}...")
    analysis = analyze_snapshot(csv_path)
    
    if analysis:
        save_analysis(analysis)
        update_changelog(analysis)
        print("Analysis complete!")
        
        # Print summary
        print(f"\nSummary:")
        print(f"  Total Agents: {analysis['total_agents']}")
        print(f"  Industries: {analysis['metrics']['industries']}")
        print(f"  Agent Types: {analysis['metrics']['agent_types']}")
        
        if 'changes' in analysis:
            print(f"  Change: {analysis['changes']['total_change']:+d} agents")
            print(f"  Growth Rate: {analysis['changes']['growth_rate']:+.1f}%")
    else:
        print("No data to analyze")

if __name__ == '__main__':
    main()
