# Support Operations Analysis

Analysis of 5,000 support tickets from July to December 2026, looking at SLA breaches, knowledge base gaps, CSAT and reopened tickets.

The data is synthetic. I generated it with `generate_data.py` (seed 42) because real ticket data from work cannot be shared.

## Data

`data/tickets.csv` — one row per ticket: category, priority, channel, resolution time, SLA target, breach flag, reopened flag, missing KB article flag and CSAT score.

## Tools

Python, pandas, matplotlib, SQL (SQLite queries in `queries.sql`).

## Main findings

- Hardware is the main SLA problem: 67.8% of its 522 tickets breached, with a median resolution time of 49.7 hours. Software bug is second at 37.1%. Password / account (0.2%) and How-to / training (2.5%) almost never breach.
- Breaches hurt satisfaction. Tickets resolved within SLA have an average CSAT of 4.76, breached tickets 3.03. Breached tickets are also reopened more often (18.5% against 5.8%).
- Knowledge base gaps are in different categories than the breaches. An article was missing for 44.9% of How-to / training tickets and 44.2% of Password / account tickets, but only 8.8% to 13.6% in the other categories. Writing those articles would mostly cut handling time and repeat questions, while SLA work should focus on Hardware and Software bug.

## How to run

```
pip install -r requirements.txt
jupyter notebook support_operations_analysis.ipynb
```

Run all cells. To regenerate the data: `python generate_data.py`
