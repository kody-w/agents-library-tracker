# Agents Library Tracker

Automated tracking and analysis of AI agents library evolution. This repository captures regular snapshots of agent data, enabling analysis of growth patterns, industry trends, and technology adoption over time.

## Overview

This repository tracks changes in the AI agents ecosystem by capturing snapshots of agent libraries and analyzing trends in:
- Total agent count growth
- Industry distribution changes
- Agent type evolution
- Function coverage expansion
- Technology component adoption

## Features

- **Manual Snapshot Capture**: Push CSV updates to create historical checkpoints
- **Automated Analysis**: Python scripts analyze changes between snapshots
- **Growth Metrics**: Track library expansion and adoption patterns
- **Trend Detection**: Identify emerging patterns in agent development
- **Historical Archive**: Complete git history of all library changes

## Repository Structure

```
├── .github/workflows/
│   └── analyze-on-push.yml   # Automated analysis on CSV updates
├── scripts/
│   ├── analyze_snapshot.py   # Snapshot analysis script
│   ├── compare_versions.py   # Version comparison tool
│   ├── generate_report.py    # Report generation
│   └── visualize_trends.py   # Trend visualization
├── data/
│   ├── snapshots/            # Historical CSV snapshots
│   └── reports/              # Generated analysis reports
├── visualizations/           # Charts and graphs
├── agents-library.csv        # Current library data
├── DASHBOARD.md              # Auto-generated metrics dashboard
└── CHANGELOG.md              # Detailed change history
```

## Usage

### Adding New Data

1. Update `agents-library.csv` with latest agent data
2. Commit and push to repository:
```bash
git add agents-library.csv
git commit -m "Update: Added X new agents - $(date +%Y-%m-%d)"
git push
```

3. GitHub Actions will automatically:
   - Create a timestamped snapshot
   - Analyze changes
   - Update dashboard
   - Generate reports

### Analyzing Historical Data

```bash
# Compare any two snapshots
python3 scripts/compare_versions.py data/snapshots/2024-01-01.csv data/snapshots/2024-02-01.csv

# Generate comprehensive report
python3 scripts/generate_report.py

# Visualize trends
python3 scripts/visualize_trends.py
```

### Viewing Metrics

- **Current Stats**: See `DASHBOARD.md` for latest metrics
- **Change History**: Check `CHANGELOG.md` for detailed changes
- **Visual Trends**: Browse `visualizations/` for charts

## Metrics Tracked

### Growth Metrics
- Total agents count
- New agents per period
- Growth rate percentage
- Acceleration/deceleration trends

### Distribution Analysis
- Industry breakdown
- Agent type distribution
- Function coverage
- Component usage patterns

### Quality Indicators
- Documentation completeness (One-pagers, Demos)
- Resource availability
- Source attribution

## Data Format

The CSV structure includes:
- **Name**: Agent identifier
- **Image**: Visual representation
- **Description**: Agent purpose
- **One-Pager**: Documentation link
- **Demo**: Demo availability
- **Agent Type**: Classification
- **Industry**: Target industry
- **Function**: Primary function
- **Components + Systems**: Technology stack
- **Additional Resources**: Extra materials
- **Source**: Origin/creator

## Contributing

To contribute new agents or corrections:
1. Update the CSV file with new entries
2. Ensure all required fields are populated
3. Submit a pull request with description of changes

## License

MIT License - See LICENSE file for details
