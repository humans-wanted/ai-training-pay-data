# AI training pay: listed hourly rates

Listed hourly rates for paid AI training work (evaluating AI answers, data annotation, writing, translation, voice work and expert review), counted from the open public listings of the platforms that offer it. Published by [Humans Wanted](https://humanswanted.io) and updated every day.

The live tables, with charts and the method, are at **https://humanswanted.io/pay**.

## What is here

| File | What it holds |
|---|---|
| `data/latest.csv` | The newest count. |
| `data/daily/<yyyy-mm-dd>.csv` | One file per day counted. |
| `data/monthly/<yyyy-mm>.csv` | The last count of each month. Each month is also published as a release. |
| `data/history.csv` | Every daily count in one long table. |

Every file has the same columns:

| Column | Meaning |
|---|---|
| `date` | The day the listings were counted (UTC). |
| `group` | `all`, `expertise`, `field`, `language` or `platform`. |
| `name` | The row within the group, for example `Medicine`, `Spanish` or a platform's name. `expertise` has one row, for listings that ask for no particular expertise. |
| `open_listings` | Open listings in the row. |
| `priced_listings` | Open listings in the row that publish an hourly rate in US dollars. Every figure rests on this number. |
| `p25_start_usd_per_hour` | 25th percentile of the listed starting rates. |
| `median_start_usd_per_hour` | Median listed starting rate. |
| `p75_start_usd_per_hour` | 75th percentile of the listed starting rates. |

## How it is counted

- The source is each platform's own public listings, read every few hours. Only contributor work counts (evaluating, annotating, writing, recording, reviewing), never a platform's staff jobs.
- A listing is "priced" when it publishes an hourly rate in US dollars. The starting rate is the low end of its range. Per-task and per-word prices, one-time fees, "up to" maximums with no starting rate, and hourly figures under $2 are left out.
- A row appears only when at least five priced listings back it.
- A listing can be in more than one field or language row, so rows within a group do not add up to the total.

## What it does not tell you

These are listings, not people or payments. One listing may take a few people or many, and a listed rate says nothing about how many hours of work there are. Nobody is guaranteed hours, and time spent on applications and assessments is often unpaid. Rates are set by each platform and can change or close without notice. Treat a figure as "what open listings said on that day", not as earnings.

## Updates

A scheduled job in this repository fetches the tables once a day and commits them when they have changed. On the first day of each month it publishes the month that just ended as a release. If the source ever returns something that does not look like the tables, the job fails and the existing data is left as it was.

## License and citation

The data is released under [Creative Commons Attribution 4.0](LICENSE) (CC BY 4.0). You may use and republish it, including commercially, as long as you credit Humans Wanted and link to https://humanswanted.io/pay.

Suggested citation:

> Humans Wanted (2026). AI training pay: listed hourly rates. https://humanswanted.io/pay

Machine-readable citation details are in [`CITATION.cff`](CITATION.cff).

## Contact

Corrections and questions: hello@humanswanted.io. If you run a platform and a figure for it looks wrong, write to the same address.
