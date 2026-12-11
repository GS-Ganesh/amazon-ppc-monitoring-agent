# Amazon PPC Monitoring Agent

An AI-assisted workflow that monitors Amazon Ads accounts every day and reports to a human reviewer. The agent is **read-only**: it never changes bids, budgets, or campaigns. It flags issues and the team decides.

## What it does
- **Daily check**: spend vs monthly limit, pacing, campaigns that stopped serving
- **Settled-day logic**: separates real problems from Amazon reporting lag
- **Negative keyword report** (every 15 days): search terms that waste spend
- **Weekly marketing reports**: promotions, creator program, events and deals

## How it works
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
| `templates/` | Report formats |
| `docs/` | Rules and architecture |
| `data/sample_*.csv` | Dummy data for testing |

## Setup
```bash
cp .env.example .env     # fill in your own values; never commit .env
pip install -r requirements.txt
python -m pytest tests
```

## Safety principles
- Read-only: all changes are made by humans
- One number per brand, with its source
- Limits not yet approved are shown as "pending approval"
- Credentials live only in `.env`

All data in this repo is dummy data.
