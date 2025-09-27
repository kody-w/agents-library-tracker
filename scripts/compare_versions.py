#!/usr/bin/env python3
"""Compare two versions of the agents library"""

import pandas as pd
import sys
from pathlib import Path

def compare_csvs(file1, file2):
    """Compare two CSV files and show differences"""
    df1 = pd.read_csv(file1)
    df2 = pd.read_csv(file2)
    
    print(f"\n📊 Comparison Report")
    print("=" * 60)
    print(f"File 1: {Path(file1).name} - {len(df1)} agents")
    print(f"File 2: {Path(file2).name} - {len(df2)} agents")
    print("=" * 60)
    
    # Overall metrics
    print(f"\n📈 Overall Changes:")
    print(f"  Total Change: {len(df2) - len(df1):+d} agents")
    print(f"  Growth Rate: {((len(df2) - len(df1)) / len(df1) * 100):+.1f}%")
    
    # Compare by Name column if exists
    if 'Name' in df1.columns and 'Name' in df2.columns:
        set1 = set(df1['Name'])
        set2 = set(df2['Name'])
        
        new_agents = set2 - set1
        removed_agents = set1 - set2
        
        print(f"\n🆕 New Agents ({len(new_agents)}):")
        for agent in list(new_agents)[:10]:
            print(f"  + {agent}")
        if len(new_agents) > 10:
            print(f"  ... and {len(new_agents) - 10} more")
        
        if removed_agents:
            print(f"\n❌ Removed Agents ({len(removed_agents)}):")
            for agent in list(removed_agents)[:10]:
                print(f"  - {agent}")
            if len(removed_agents) > 10:
                print(f"  ... and {len(removed_agents) - 10} more")
    
    # Compare distributions
    for column in ['Industry', 'Agent Type', 'Function']:
        if column in df1.columns and column in df2.columns:
            dist1 = df1[column].value_counts()
            dist2 = df2[column].value_counts()
            
            print(f"\n📊 {column} Changes:")
            
            all_categories = set(dist1.index) | set(dist2.index)
            changes = []
            
            for cat in all_categories:
                count1 = dist1.get(cat, 0)
                count2 = dist2.get(cat, 0)
                change = count2 - count1
                if change != 0:
                    changes.append((cat, count1, count2, change))
            
            changes.sort(key=lambda x: abs(x[3]), reverse=True)
            
            for cat, c1, c2, change in changes[:5]:
                print(f"  {cat}: {c1} → {c2} ({change:+d})")

def main():
    if len(sys.argv) < 3:
        print("Usage: python compare_versions.py <file1.csv> <file2.csv>")
        sys.exit(1)
    
    file1 = sys.argv[1]
    file2 = sys.argv[2]
    
    if not Path(file1).exists():
        print(f"Error: {file1} not found")
        sys.exit(1)
    
    if not Path(file2).exists():
        print(f"Error: {file2} not found")
        sys.exit(1)
    
    compare_csvs(file1, file2)

if __name__ == '__main__':
    main()
