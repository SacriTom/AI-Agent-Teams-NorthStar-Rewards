# Analytics Dashboard Specification

## Agent 03: Max the Maker | Team AWESOME

**Date:** 2026-02-10
**Purpose:** Define the management dashboard for monitoring NorthStar Rewards programme health, tracking KPIs against Dana's targets, and enabling data-driven decisions.

---

## 1. Dashboard Overview

### 1.1 Users & Access

| Role | Access Level | Primary Use |
|------|-------------|-------------|
| Executive (CEO, CMO) | Read-only, summary views | Weekly health check, board reporting |
| Programme Manager | Full access | Daily monitoring, campaign decisions |
| Marketing Team | Campaign & segment views | Campaign performance, A/B testing |
| Store Manager | Own-store view | Local performance, barista KPIs |
| Data Team | Full access + raw exports | Deep analysis, model tuning |

### 1.2 Dashboard Structure

```
NorthStar Rewards Dashboard
├── 1. Executive Summary (single page)
├── 2. Engagement Health
├── 3. Acquisition & Onboarding
├── 4. Retention & Churn
├── 5. Revenue & Economics
├── 6. Gamification Performance
├── 7. Segment Deep Dive
├── 8. Store Performance
└── 9. Campaign Tracker
```

---

## 2. Executive Summary Dashboard

**Refresh:** Real-time (30-second cache)
**Audience:** All stakeholders

### Metrics Grid (Top Row)

| Metric | Display | Source | Target |
|--------|---------|--------|--------|
| Active Members (30-day) | Big number + trend arrow | `members` WHERE last_visit >= NOW()-30d | 35,000 (6mo) |
| DAU | Big number + sparkline (7-day) | `app_events` WHERE date = TODAY | 6,500 (6mo) |
| NPS Score | Gauge (−100 to +100) | Quarterly survey | +15 (6mo) |
| Monthly Revenue (Loyalty) | Big number + MoM % | `transactions` SUM(amount) | £1.1M (6mo) |
| Welcome Week Completion Rate | Percentage + trend | `challenge_progress` WHERE type = WELCOME | 55% |
| Avg Streak Length | Number + trend | `streaks` AVG(current_length) | 4.5 days |

### Engagement Funnel (Centre)

Visual funnel showing current conversion rates:

```
Sign-Up → Welcome Week Start → WW Complete → 2nd Week Active → Monthly Active → 3-Month Retained
100%    →       92%          →     55%     →      45%        →     38%       →      30%
```

Compare against old funnel (greyed overlay):
```
100%    →       92%          →      0%     →      36%        →     19%       →      19%
```

### Trend Charts (Bottom)

- **Active Members:** 6-month line chart (daily granularity)
- **Revenue:** Monthly bar chart (loyalty vs non-loyalty split)
- **Churn Rate:** Weekly line chart with target line overlay

---

## 3. Engagement Health Dashboard

### 3.1 Key Metrics

| Metric | Visualisation | Query Logic |
|--------|--------------|-------------|
| WAU / MAU Ratio | Percentage gauge | Weekly active / Monthly active |
| Avg App Sessions/Week | Line chart (weekly) | `app_events` GROUP BY week |
| Avg Session Duration | Line chart (weekly) | `app_events` AVG(duration) |
| Push Notification Opt-in Rate | Percentage gauge + trend | `members` WHERE push_enabled = TRUE / total |
| Feature Usage Heatmap | Colour-coded grid | `app_events` GROUP BY feature |

### 3.2 Engagement Score Distribution

- **Histogram:** Distribution of engagement scores (0–100) across all active members
- **Risk Breakdown:** Pie chart showing Low / Medium / High risk members
- **Trend:** Weekly line chart of average engagement score

### 3.3 Alerts

| Alert | Condition | Action |
|-------|-----------|--------|
| DAU Drop | DAU falls >15% WoW | Notify Programme Manager |
| Engagement Score Decline | Avg score drops >5pts in a week | Trigger analysis |
| Push Opt-in Stall | Opt-in rate plateaus for 2+ weeks | Review opt-in UX |

---

## 4. Acquisition & Onboarding Dashboard

### 4.1 Sign-Up Metrics

| Metric | Visualisation |
|--------|--------------|
| Daily Sign-ups | Line chart with 7-day moving average |
| Sign-up Channel | Stacked bar (in-store, organic, referral, campaign) |
| Sign-up to First Visit | Distribution histogram (hours/days) |
| Push Opt-in at Sign-up | Percentage trend |

### 4.2 Welcome Week Performance

| Metric | Visualisation |
|--------|--------------|
| Welcome Week Start Rate | Percentage of new sign-ups |
| Challenge 1 Completion (Welcome Back) | Percentage + funnel step |
| Challenge 2 Completion (Taste Explorer) | Percentage + funnel step |
| Challenge 3 Completion (Three's the Charm) | Percentage + funnel step |
| Overall Completion Rate | Big number + target line |
| Avg Stars Earned in Welcome Week | Number |
| Time to Complete | Distribution histogram |

### 4.3 Welcome Week Funnel

```
Signed Up → Started WW → Challenge 1 → Challenge 2 → Challenge 3 → WW Complete
  100%    →    92%     →     68%     →     52%     →     48%     →     45%
```

---

## 5. Retention & Churn Dashboard

### 5.1 Cohort Retention

- **Retention Heatmap:** Monthly cohort retention (% active at Month 1, 2, 3, 4, 5, 6)
- **Day-7 / Day-14 / Day-30 Return Rates:** Line charts with target overlays
- **Free Drink Cliff Metric:** % of members who make a 2nd purchase within 14 days

### 5.2 Churn Indicators

| Metric | Visualisation |
|--------|--------------|
| Members at Risk (engagement score < 30) | Big number + list |
| Anti-Churn Triggers Fired (daily) | Stacked bar by trigger type |
| Anti-Churn Conversion Rate | % of triggered members who returned |
| Segment Migration | Sankey diagram (monthly flow between segments) |

### 5.3 Churn Prevention Performance

| Trigger | Fired | Converted | Rate | Revenue Saved |
|---------|-------|-----------|------|--------------|
| Streak Break (2-day) | Count | Count | % | £ estimate |
| 7-Day Inactive | Count | Count | % | £ estimate |
| 14-Day Inactive | Count | Count | % | £ estimate |
| 30-Day Churn Zone | Count | Count | % | £ estimate |

---

## 6. Revenue & Economics Dashboard

### 6.1 Revenue Metrics

| Metric | Visualisation |
|--------|--------------|
| Loyalty Revenue (monthly) | Bar chart + target line |
| Loyalty % of Total Revenue | Percentage gauge |
| Revenue per Active Member | Line chart (monthly) |
| Revenue Uplift vs. Pre-Launch | Big number (£ and %) |
| Incremental Revenue from Programme | Calculated: loyalty member spend minus non-loyalty baseline |

### 6.2 Programme Economics

| Metric | Visualisation |
|--------|--------------|
| Stars Issued (monthly) | Bar chart |
| Stars Redeemed (monthly) | Bar chart |
| Breakage Rate | Percentage (Stars never redeemed / issued) |
| Reward Cost (monthly) | £ value of redeemed rewards |
| Effective Reward Rate | % (reward value / member spend) |
| Programme ROI | (Incremental revenue − programme cost) / programme cost |

### 6.3 Reward Redemption Analysis

| Reward | Redemptions | % of Total | Avg Stars at Redemption |
|--------|-------------|-----------|------------------------|
| Free Baked Good (30★) | Count | % | Number |
| Free Standard Drink (60★) | Count | % | Number |
| Free Premium Drink (90★) | Count | % | Number |
| Drink + Food Combo (120★) | Count | % | Number |
| Barista's Choice (200★) | Count | % | Number |
| Reusable Cup (300★) | Count | % | Number |
| Coffee Masterclass (500★) | Count | % | Number |

---

## 7. Gamification Performance Dashboard

### 7.1 Streaks

| Metric | Visualisation |
|--------|--------------|
| Active Streaks (today) | Big number |
| Streak Length Distribution | Histogram (1, 2, 3, ..., 30+ days) |
| Avg Streak Length | Number + trend |
| Streak Milestone Hits (3/7/14/30) | Bar chart |
| Streak Savers Used (Regular+ only) | Count + % of eligible |
| Streak vs. Visit Frequency Correlation | Scatter plot |

### 7.2 Weekly Challenges

| Metric | Visualisation |
|--------|--------------|
| Participation Rate | % of active members |
| Completion Rate | % of participants |
| Most Popular Challenge Type | Ranked list |
| Bonus Stars Awarded (weekly) | Bar chart |
| Challenge Impact on Visit Frequency | Before/after comparison |

### 7.3 Challenge Performance by Type

| Challenge Type | Participation | Completion | Avg Bonus Stars | Visit Uplift |
|---------------|--------------|-----------|----------------|-------------|
| Frequency | % | % | Number | % |
| Discovery | % | % | Number | % |
| Time-Based | % | % | Number | % |
| Upsell | % | % | Number | % |
| Social | % | % | Number | % |
| Seasonal | % | % | Number | % |

---

## 8. Segment Deep Dive Dashboard

### 8.1 Segment Overview

- **Segment Distribution:** Donut chart showing current segment sizes
- **Segment Migration:** Monthly Sankey diagram
- **Segment Health Scores:** Bar chart of average engagement scores per segment

### 8.2 Per-Segment Drill-Down

Each segment gets a detail panel with:

| Metric | Description |
|--------|-------------|
| Size & Trend | Member count + MoM change |
| Avg Visits/Week | With trend |
| Avg Spend/Visit | With trend |
| Tier Distribution | % in Explorer / Regular / Connoisseur |
| Top Rewards Redeemed | Ranked list |
| Challenge Participation | % rate |
| Avg Streak Length | Number |
| NPS Score | Segment-specific |

---

## 9. Store Performance Dashboard

### 9.1 Store Leaderboard

| Metric | Visualisation |
|--------|--------------|
| Top 10 Stores by Loyalty Revenue | Bar chart |
| Top 10 Stores by Sign-ups | Bar chart |
| Top 10 Stores by Welcome Week Completion | Bar chart |
| Bottom 10 Stores by Active Rate | Bar chart (attention needed) |

### 9.2 Store Detail View

Each store gets:
- Member count and active rate
- Revenue trend (monthly)
- Top-selling rewards
- Barista performance (sign-ups prompted)
- Local challenges performance

### 9.3 Regional Heatmap

Map visualisation showing:
- Store locations coloured by engagement health
- Bubble size = member count
- Drill-down to store detail on click

---

## 10. Technical Specifications

### 10.1 Data Sources

| Source | Refresh Rate | Table(s) |
|--------|-------------|----------|
| Member profiles | Real-time | `members` |
| Transactions | Real-time | `transactions` |
| App events | 5-minute batch | `app_events` |
| Challenge progress | Real-time | `challenge_progress` |
| Streaks | Real-time | `streaks` |
| Notifications | Hourly batch | `notifications` |
| Survey / NPS | Quarterly manual | `surveys` |

### 10.2 Recommended Tech Stack

| Component | Recommendation |
|-----------|---------------|
| Data warehouse | BigQuery or Snowflake |
| ETL / Pipelines | dbt + Airflow |
| Dashboard tool | Looker, Tableau, or Metabase |
| Alerting | PagerDuty or Slack integration |
| Export | Scheduled CSV/PDF reports |

### 10.3 Access Control

| Role | Dashboards | Export | Alerts |
|------|-----------|--------|--------|
| Executive | Summary only | PDF reports | Weekly digest |
| Programme Manager | All | All formats | Real-time |
| Marketing | Segments, Campaigns | CSV | Campaign alerts |
| Store Manager | Own store only | PDF | Store alerts |
| Data Team | All + raw queries | All | All |

---

*Dashboard specification prepared by Max the Maker, Agent 03 of Team AWESOME.*
