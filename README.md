# Subscription Revenue & Churn Analysis

I built this to answer a question every subscription business cares about: who's leaving, when, and what's it costing in recurring revenue? Then to point at where retention effort actually pays off.

**[View the live interactive dashboard](https://public.tableau.com/views/SubscriptionRevenueChurnAnalysis/Dashboard1)**

![Dashboard](images/churn-dashboard.png)

## The result

Churn is overwhelmingly an early-life problem. Half of new customers leave within their first six months, and month-to-month customers churn 15x more than those on two-year contracts. There's £139K of monthly recurring revenue sitting with churned customers. The upside: a churn model can target the riskiest 10% and find nearly 3x more churners than random outreach.

## Why it matters

Keeping a subscriber is far cheaper than winning one, so the real question isn't "how many leave?" but "which ones, when, and is it worth intervening?" This pins down where the leak is and what fixing it is worth, rather than just reporting an overall churn number.

## The data

IBM Telco Customer Churn (7,043 customers): tenure, charges, contract type, payment method, services, and a churn flag. It's a snapshot rather than a time series, so I built cohorts on the tenure axis (grouping by how long customers have subscribed) rather than calendar signup months, a legitimate way to read retention from snapshot data.

## How I did it

- **SQL** to find where churn concentrates: by contract type, by tenure band, and the revenue at risk. Month-to-month churns at 42.7% vs 2.8% on two-year contracts.
- **A retention cohort table** as the centrepiece: of customers at each tenure band, what share are still active. Retention runs from 47% in the first six months to 93% past five years.
- **Python** to model it. I benchmarked a logistic regression against a random forest, validated on a stratified hold-out, and judged on recall rather than accuracy. The logistic model matched the forest (ROC-AUC 0.85) and caught 80% of churners, so I'd ship the one I can explain.
- **A lift chart** to make it actionable: targeting the top risk decile finds 2.72x more churners than random.

## What stood out

1. **Churn is front-loaded.** Retention jumps from 47% (first six months) to 93% (five years plus). Survive the early window and customers get dramatically stickier.
2. **Contract type is the biggest lever.** Month-to-month churns 15x more than two-year, and the model's feature importance agrees, so it's not an artefact of one method.
3. **The risk is targetable.** A simple, explainable model captures nearly 3x the churners per pound of retention spend if you focus on the top decile.

## What I'd recommend

Put retention effort into the first six months, where the leak is, not across the whole base. Move month-to-month customers onto longer contracts (the biggest lever), and use the model to target the top risk decile. With £139K of monthly revenue in churn, even a few points of early-life retention is real money back.

## What's in here

* `README.md`: this write-up
* `images/`: dashboard screenshots
* `/sql`: the churn, cohort, and revenue queries
* `/notebooks`: the modelling, validation, and lift analysis

## Tools

SQL (SQLite), Python (pandas, scikit-learn), Tableau Public
