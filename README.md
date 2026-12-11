# Amazon PPC Monitoring Agent

[![tests](https://github.com/GS-Ganesh/amazon-ppc-monitoring-agent/actions/workflows/tests.yml/badge.svg)](https://github.com/GS-Ganesh/amazon-ppc-monitoring-agent/actions/workflows/tests.yml)

An AI-assisted workflow that monitors Amazon Ads accounts every day and reports to a human reviewer. The agent is **read-only**: it never changes bids, budgets, or campaigns. It flags issues and the team decides.

> **What is in this repo:** the sanitized rules engine, report formats and a runnable demo, all on fictional data. The connection to a live ads account and the step that posts to a task board are described here but not included.

## See it work

```bash
pip install -r requirements.txt
python demo.py
```

It prints a daily check and a negative keyword report. Extract (full version in [docs/sample_report.md](docs/sample_report.md)):

| Brand | Spent | Limit | % used | % of month | Days left |
|---|---|---|---|---|---|
| Brand A | $889.16 | $900 | 98.8% | 51.6% | 0.2 |
| Brand B | $734.95 | CONFLICT | - | 51.6% | - |
| Brand C | $823.98 | $1,800 (pending approval) | 45.8% | 51.6% | 19.0 |

When two sources disagree on a limit, the agent reports the conflict and asks a person instead of guessing.

## What it does
- **Daily check**: spend vs monthly limit, pacing, campaigns that stopped serving
- **Settled-day logic**: separates real problems from Amazon reporting lag
- **Negative keyword report** (every 15 days): search terms that waste spend
- **Weekly marketing reports**: promotions, creator program, events and deals (template only in this repo)

## How it works

```mermaid
flowchart LR
    A[Ads data source] --> B[Campaign by day rows]
    B --> C{Is the day settled?}
    C -- no --> L[Mark as reporting lag]
    C -- yes --> R[Rules: pacing, not serving, negative keywords]
    L --> D[Draft report]
    R --> D
    D --> H[A person reviews]
    H --> P[Posted to the team]
```

1. Pull campaign-by-day data from an ads data source (API or connector)
2. Run the rules in `src/` (settled days, pacing, not-serving, negative keywords)
3. Fill a template from `templates/`
4. Post the draft to a task board or chat for human review

## Project layout
| Path | Purpose |
|---|---|
| `src/settled_days.py` | Decides which days have complete data |
| `src/pacing.py` | Spend vs limit vs share of month elapsed |
| `src/not_serving.py` | Finds campaigns that stopped serving |
| `src/negative_keywords.py` | Builds the negative keyword shortlist |
| `src/report.py` | Turns the results into markdown drafts |
| `demo.py` | Runs everything on the sample data |
| `templates/` | Report formats |
| `docs/` | Rules and architecture |
| `data/sample_*.csv` | Dummy data for testing |

## Tests
```bash
python -m pytest tests
```

To connect a live account, copy `.env.example` to `.env`, fill in your own values and add your own data pull. Never commit `.env`.

## Cases the rules handle
- A campaign that went dark and recovered is not reported
- The same campaign name under two brands stays separate
- A missing row is treated as reporting lag, not as a stopped campaign
- A missing limit shows as unknown, never as 0% used
- A sale in any campaign, in any capitalisation, protects a search term from being blocked

## Safety principles
- Read-only: all changes are made by humans
- One number per brand, with its source
- Limits not yet approved are shown as "pending approval"
- Credentials live only in `.env`

All data in this repo is dummy data.
