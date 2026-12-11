# Architecture

```
Ads data source -> pull (campaign x day) -> rules engine -> template -> draft
                                                                    |
                                                         human review -> post
```

- **Data**: campaign-by-day rows (date, brand, campaign, status, impressions, spend, sales)
- **Rules engine**: pure functions in `src/`, easy to unit test
- **Output**: markdown drafts from `templates/`; long reports split into parts
- **Human in the loop**: nothing is posted or changed without review
