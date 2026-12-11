# Rules

## Day status
- **Settled day**: row count is within 2% of a full day AND spend moved less than 1% since the previous pull.
- **Report lag**: a campaign row is missing. Missing rows alone mean lag, not a problem.
- **Not serving**: a campaign that served on settled days and whose latest row has 0 impressions. A campaign that recovered is not reported.

## Reporting
- Put "Days left / not serving" at the top.
- Show one number per brand: spent, limit, % used vs % of month elapsed, days left.
- For each not-serving campaign: first dark day and last daily spend.
- Every claim names its data source.
- Unapproved limits are labeled "pending approval".
- Conflicting limits are labeled CONFLICT and escalated to a decision maker.

## Targets (example)
- ACOS under 25% (20 to 25% acceptable, above 25% not)
- TACOS under about 8%

## Negative keywords (every 15 days)
- Spend of at least $3 in the last 30 days with zero sales
- No sales in the last 6 months either
- Added up across campaigns, ignoring capital letters and extra spaces
- Not targeted as a keyword in any active campaign
- Cap suggestions at 5 to 10 per week to protect performance
- Human reviews and applies; the agent only recommends

## Out of scope
The agent does not change bids, budgets, placements, or targeting.
