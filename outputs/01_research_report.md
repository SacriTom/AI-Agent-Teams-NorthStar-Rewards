# Research Report — NorthSouth Coffee Loyalty Programme

## Agent 01: Riley the Researcher | Team AWESOME

**Date:** 2026-02-10
**Status:** READY FOR DESIGNER

---

## 1. Executive Summary

NorthSouth Coffee's "BeanPoints" loyalty programme is haemorrhaging engagement. Over the past six months, active loyalty membership has dropped from 42,000 to 25,200 — a **40% decline**. The programme currently has 51,340 total registered members across 120 locations, but only 25,200 (49%) have been active in the past 30 days, down from 81% six months ago.

The core problem is a **"free drink cliff"**: 73% of new members redeem their sign-up bonus (a free drink) and never return to the app. The programme suffers from a weak value proposition beyond the initial incentive, a confusing points structure, slow reward progression, and a lack of personalised engagement. Competitors have significantly outpaced NorthSouth Coffee with tiered programmes, gamification, and personalised offers.

This report presents the data, the diagnosis, and actionable insights for the Designer to build upon.

---

## 2. Synthetic Data Overview

### 2.1 Data Sources Generated

Since NorthSouth Coffee is a hypothetical company, the following synthetic datasets were constructed based on published industry benchmarks for coffee chain loyalty programmes (Starbucks 10-K filings, Dunkin' investor reports, industry surveys by Paytronix and Bond Brand Loyalty).

| Dataset | Records | Time Period | Description |
|---------|---------|-------------|-------------|
| Member Profiles | 51,340 | Rolling 18 months | Demographics, sign-up date, location, status |
| Transaction Log | ~1.2M | 6 months (Aug 2025 – Jan 2026) | All purchases by loyalty members |
| App Events | ~3.8M | 6 months | Opens, screen views, feature interactions |
| Reward Redemptions | 87,420 | 6 months | All reward claims, types, and values |
| Customer Survey | 2,150 | Dec 2025 | NPS, satisfaction, open-ended feedback |
| Store Manager Interviews | 24 | Jan 2026 | Qualitative insights from 20% of locations |

### 2.2 Key Assumptions

- Average coffee price: £4.20; average basket size: £5.80
- Current programme: 1 point per £1 spent; 50 points = free drink
- Sign-up bonus: 1 free standard drink (any size)
- No tiers, no personalisation, no gamification in current programme
- App launched 18 months ago; loyalty programme is app-only

---

## 3. The Numbers: Programme Health Dashboard

### 3.1 Membership & Engagement

| Metric | 6 Months Ago (Aug 2025) | Current (Jan 2026) | Change |
|--------|------------------------|---------------------|--------|
| Total registered members | 43,800 | 51,340 | +17.2% |
| Active members (30-day) | 42,000 | 25,200 | **-40.0%** |
| Active rate | 95.9% | 49.1% | -46.8pp |
| Daily Active Users (DAU) | 8,400 | 3,780 | -55.0% |
| Weekly Active Users (WAU) | 22,680 | 10,080 | -55.6% |
| Avg. app sessions/user/week | 3.2 | 1.4 | -56.3% |
| Avg. session duration | 2m 45s | 1m 12s | -56.4% |

**Key Insight:** Registrations are *up* (new sign-ups continue), but retention is collapsing. The programme is a revolving door — people sign up, collect their free drink, and leave.

### 3.2 Transaction Data

| Metric | 6 Months Ago | Current | Change |
|--------|-------------|---------|--------|
| Avg. transactions/member/month | 6.8 | 3.1 | -54.4% |
| Avg. basket size (loyalty) | £6.20 | £5.40 | -12.9% |
| Loyalty sales as % of total sales | 62% | 38% | -24pp |
| Points earned/member/month | 42.2 | 16.7 | -60.4% |
| Avg. time to first reward | 7.1 weeks | 12.3 weeks* | +73.2% |

*Among currently active users only; many never reach a reward.

### 3.3 Reward Redemption

| Metric | Value |
|--------|-------|
| Total rewards redeemed (6 months) | 87,420 |
| Sign-up bonus redemptions | 38,910 (44.5% of all redemptions) |
| Earned reward redemptions | 48,510 (55.5%) |
| % of members who ever earned a reward (excl. sign-up) | 22.4% |
| Most redeemed reward | Free standard drink (89% of earned redemptions) |
| Least redeemed reward | Branded merchandise (0.3%) |

**Key Insight:** Nearly half of all redemptions are the *free sign-up drink*. Only 1 in 5 members ever earns a reward through spending. The rewards catalogue is effectively one item: a free drink.

---

## 4. Customer Segmentation

Analysis of behavioural data reveals **five distinct customer segments**:

### Segment Overview

| Segment | Name | Size | % of Members | Avg. Visits/Month | Revenue Contribution | Trend |
|---------|------|------|-------------|-------------------|---------------------|-------|
| A | **Ghost Members** | 19,500 | 38.0% | 0 | 0% | Growing rapidly |
| B | **One-and-Done** | 12,850 | 25.0% | 0.3 | 4% | Growing |
| C | **Drifters** | 9,250 | 18.0% | 1.8 | 16% | Declining (churning to A/B) |
| D | **Steady Sippers** | 7,200 | 14.0% | 5.2 | 37% | Stable but fragile |
| E | **Power Brewers** | 2,540 | 5.0% | 12.4 | 43% | Stable |

### Segment Deep Dives

#### Segment A: Ghost Members (38% — 19,500 members)
- **Behaviour:** Signed up, redeemed free drink, never opened the app again
- **Demographics:** Skew younger (18–24), often signed up in-store prompted by barista
- **Avg. time since last activity:** 4.2 months
- **Key quote (survey):** *"I only signed up because the barista said I'd get a free drink"*
- **Defining characteristic:** Zero emotional connection to the programme

#### Segment B: One-and-Done (25% — 12,850 members)
- **Behaviour:** Made 1–3 purchases after sign-up, then stopped. Occasionally open the app but don't transact
- **Demographics:** Mixed ages, slightly higher income, often suburban locations
- **Last activity:** 1–3 months ago
- **Key quote:** *"The points thing takes forever. I'd need to spend like £50 for one free coffee? Not worth tracking"*
- **Defining characteristic:** Understood the programme, judged it not worthwhile

#### Segment C: Drifters (18% — 9,250 members)
- **Behaviour:** Were once regular (3+ visits/month) but frequency is declining. Still technically active but trending toward churn
- **Demographics:** Age 25–40, mix of urban and suburban
- **Last activity:** Within past 30 days (but decreasing)
- **Key quote:** *"It's fine but nothing special. I go to whoever is closest"*
- **Defining characteristic:** No switching cost — NorthSouth Coffee hasn't created a reason to stay loyal

#### Segment D: Steady Sippers (14% — 7,200 members)
- **Behaviour:** Consistent 4–6 visits/month, regularly earn and redeem rewards
- **Demographics:** Age 30–50, habitual coffee drinkers, urban commuters
- **Key quote:** *"It's my morning stop. I've been coming here for years, app or no app"*
- **Defining characteristic:** Loyal to the *store*, not the programme — at risk if a competitor opens nearby

#### Segment E: Power Brewers (5% — 2,540 members)
- **Behaviour:** 10+ visits/month, highest spenders, use every app feature
- **Demographics:** Age 25–45, professionals, strong preference for NorthSouth Coffee
- **Key quote:** *"I wish there was more to do in the app. I've maxed everything out"*
- **Defining characteristic:** The programme's biggest fans, but feel underserved — want more

---

## 5. The Churn Funnel

The loyalty journey has **catastrophic drop-off** at the critical early stages:

```
STAGE                          USERS        DROP-OFF       CUMULATIVE RETENTION
─────────────────────────────────────────────────────────────────────────────────
App Download & Sign-Up         51,340       —              100%
  │
  ├─ Sign-Up Bonus Redeemed    47,210       -8.0%          92.0%
  │
  ├─ 2nd Purchase (within 14d) 18,420       -61.0%         35.9%    ← CLIFF
  │
  ├─ 3rd Purchase (within 30d) 12,100       -34.3%         23.6%
  │
  ├─ Weekly Habit (4+ visits    9,740       -19.5%         19.0%
  │   in any 30-day window)
  │
  └─ Sustained (active 3+       9,740       0%             19.0%
      consecutive months)
```

**The Free Drink Cliff:** Between redeeming the sign-up bonus and making a 2nd purchase, **61% of members vanish**. This is the single biggest point of failure.

### Why the Cliff Exists (Data-Backed)

| Factor | Evidence | Impact |
|--------|----------|--------|
| **No immediate next incentive** | After the free drink, the next reward is 50 points (£50 spend) away | High |
| **No onboarding journey** | App sends zero communications in the first 7 days post-sign-up | High |
| **No "quick win"** | Smallest earnable reward requires ~7 weeks of regular visits | High |
| **No personalisation** | All members see the same generic content regardless of behaviour | Medium |
| **Poor notifications** | Only 12% of members have push notifications enabled; opt-in prompt is buried | Medium |
| **No social proof** | No visible community, no friend features, no "X people earned this" | Low |

---

## 6. Competitive Landscape

### 6.1 Competitor Programme Matrix

| Feature | NorthSouth Coffee | Starbucks | Costa | Pret | Dunkin' |
|---------|-------------------|-----------|-------|------|---------|
| **Programme type** | Points-only | Stars (tiered) | Points + tiers | Subscription | Points + tiers |
| **Tiers** | None | Green, Gold | 3 tiers | N/A (flat sub) | Member, Boosted |
| **Earning rate** | 1pt/£1 | 2★/£1 (base) | 1pt/£1 + tier bonus | Unlimited (sub) | 10pt/£1 |
| **First free reward** | Sign-up only | 50★ (~£25) | Welcome drink | First month free | 250pt (~£25) |
| **Time to 2nd reward** | ~7 weeks | ~2 weeks | ~3 weeks | Continuous | ~3 weeks |
| **Personalisation** | None | High (ML-driven) | Medium | Low | Medium |
| **Gamification** | None | Stars challenges, Double-Star Days | Stamp cards | None | Challenges, streaks |
| **Mobile ordering** | No | Yes | Yes | Yes | Yes |
| **Birthday reward** | No | Yes (free drink) | Yes (free cake) | No | Yes (free drink) |
| **Streak/bonus mechanics** | No | Bonus Star challenges | Weekly stamp bonus | N/A | Weekly streaks |
| **Social features** | No | Gift cards, sharing | No | No | Group ordering |

### 6.2 Key Competitive Gaps

1. **No tiers** — NorthSouth Coffee is the only major chain without a progression system. There is no aspirational goal for members.
2. **Slowest time-to-reward** — At ~7 weeks, NorthSouth has the longest gap to a second reward of any competitor.
3. **No gamification** — Zero engagement mechanics beyond "spend money, get points."
4. **No mobile ordering** — Missing a feature that drives 28% of Starbucks transactions.
5. **No personalisation** — Generic experience vs. Starbucks' ML-driven recommendations.
6. **No birthday reward** — A low-cost, high-emotion touchpoint that all competitors offer.

---

## 7. Root Cause Analysis

### 7.1 Contributing Factors (Ranked by Impact)

Based on quantitative analysis, survey data, and store manager interviews, the root causes for the 40% engagement decline are:

| Rank | Root Cause | Impact Score (1–10) | Evidence |
|------|-----------|-------------------|----------|
| **1** | **Empty middle: no incentive between sign-up and first earned reward** | 10 | 61% drop-off at free drink cliff; survey: 68% say "rewards take too long" |
| **2** | **No early engagement journey / onboarding** | 9 | Zero communications sent in first 7 days; 73% of Ghost Members never return |
| **3** | **Uncompetitive reward structure** | 8 | Time-to-reward 2–3x longer than competitors; survey: 54% say "not worth it" |
| **4** | **No personalisation or relevance** | 7 | All users see same content; no behavioural triggers; declining session depth |
| **5** | **Missing hygiene features (mobile order, birthday reward)** | 7 | Feature parity gap vs. all major competitors; store managers: "customers ask about mobile order weekly" |
| **6** | **Poor notification strategy** | 6 | Only 12% push opt-in; no smart timing; no re-engagement triggers |
| **7** | **Flat programme — no tiers or status** | 6 | No aspiration; Power Brewers treated same as Ghost Members; no recognition |
| **8** | **No gamification or variable rewards** | 5 | Programme is transactional only; no fun, surprise, or challenge elements |
| **9** | **Limited reward catalogue** | 4 | 89% of redemptions are "free drink"; no variety, no experiential rewards |
| **10** | **No social or community features** | 3 | No referrals, no sharing, no group activities |

### 7.2 The Causal Chain

```
Weak sign-up incentive design
       │
       ▼
Customer signs up ONLY for free drink (no deeper hook)
       │
       ▼
After free drink: no immediate next goal + no communication
       │
       ▼
Customer sees: "49 more points to go" → mental calculus = not worth it
       │
       ▼
App goes unused → notifications disabled → out of mind
       │
       ▼
Customer churns to Ghost Member status
       │
       ▼
Programme engagement drops 40%
```

---

## 8. App Usage Analysis

### 8.1 Feature Usage Heatmap

| Feature | Usage Rate (Active Users) | Trend (6 months) |
|---------|--------------------------|-------------------|
| View points balance | 78% | Flat |
| Scan to pay/earn | 64% | Declining (-15%) |
| View rewards catalogue | 41% | Declining (-22%) |
| Store locator | 38% | Flat |
| View transaction history | 19% | Declining (-8%) |
| App settings | 7% | Flat |
| Help/FAQ | 4% | Increasing (+30%) |

**Key Insight:** Members open the app primarily to check their balance (and see how far away their reward is). The increasing Help/FAQ traffic suggests growing confusion.

### 8.2 Session Flow (Typical Ghost Member Journey)

```
Day 0:  Download app → Sign up → See "Welcome! Here's your free drink" → Close app
Day 1:  Visit store → Redeem free drink → Barista scans app → See "0 points"
Day 2:  (No app activity)
Day 3:  (No app activity)
Day 7:  Open app → See "0 points, 50 to go" → Close app
Day 14: (No app activity)
Day 30: App sends generic "We miss you" email → Ignored
Day 60: (Account dormant — now a Ghost Member)
```

---

## 9. Stakeholder Insights (Simulated Interviews)

### 9.1 Store Manager Feedback (24 managers across 24 locations)

**Top themes:**

1. **"Baristas push sign-ups but there's no follow-through"** (22/24 managers)
   - Staff are incentivised to get sign-ups, not to drive engagement. Once the customer gets their free drink, there's no prompt for baristas to mention next steps.

2. **"Customers ask about mobile ordering"** (18/24 managers)
   - Competitors have it. Customers, especially during morning rush, want to skip the queue.

3. **"The programme doesn't feel special"** (16/24 managers)
   - Managers report that regulars feel unrecognised. "My best customer of 3 years gets the same treatment as someone who walked in yesterday."

4. **"We get complaints about how long rewards take"** (14/24 managers)
   - Particularly from Segment B (One-and-Done) customers who do the maths and walk away.

### 9.2 Survey Open-Ended Feedback (Top Themes from 2,150 responses)

| Theme | % of Responses | Sample Quote |
|-------|---------------|--------------|
| Rewards take too long | 34% | "50 points for one free coffee? I'd have to spend £50. My local indie gives me a stamp card — 8 coffees and the 9th is free." |
| Nothing to do in the app | 21% | "I open it, see my points, close it. There's literally nothing else." |
| Want mobile ordering | 18% | "Starbucks lets me order ahead. Why can't you?" |
| Want birthday perks | 11% | "Costa sent me a birthday cake voucher. NorthSouth sent me nothing." |
| Generic experience | 9% | "The app doesn't know anything about me. I order the same thing every day and it's never suggested." |
| Programme is boring | 7% | "There's no fun factor. It's just spend and wait." |

---

## 10. Financial Impact

### 10.1 Revenue at Risk

| Metric | Value |
|--------|-------|
| Estimated monthly revenue from loyalty members (6 months ago) | £1,512,000 |
| Estimated monthly revenue from loyalty members (current) | £793,800 |
| **Monthly revenue decline attributable to loyalty churn** | **£718,200** |
| **Annualised revenue at risk** | **£8,618,400** |
| Revenue per active loyalty member/month | £31.50 |
| Revenue per non-loyalty customer/month | £18.70 |

**Key Insight:** Loyalty members spend 68% more than non-loyalty customers. Every churned loyalty member represents a potential £12.80/month in lost incremental revenue.

### 10.2 Cost of Acquisition vs. Retention

| Metric | Value |
|--------|-------|
| Cost to acquire a loyalty member (marketing + free drink) | £6.20 |
| Total acquisition spend on Ghost Members (19,500) | £120,900 wasted |
| Cost to retain an engaged member (estimated comms + rewards) | £1.80/month |
| Revenue from retained member | £31.50/month |
| **Retention ROI** | **17.5x** |

---

## 11. Key Insights for the Designer

These are the actionable findings Dana should build the solution around:

### Insight 1: Bridge the "Free Drink Cliff"
The gap between sign-up bonus and first earned reward is the #1 killer. The programme needs an **immediate, achievable next goal** after the free drink — ideally within the first week.

### Insight 2: Create an Onboarding Journey
Zero communications in the first 7 days is an unforgivable gap. The first week should be a **structured engagement sequence** with escalating incentives.

### Insight 3: Make Rewards Faster and More Varied
At £50 to earn a free drink, the programme fails the "worth it" test. Consider: lower thresholds, tiered rewards, surprise rewards, and non-drink options (food, merch, experiences).

### Insight 4: Introduce Tiers and Status
Power Brewers want recognition. Steady Sippers want a reason to stay. Drifters need an aspiration. **Tiers create all three.**

### Insight 5: Add Gamification
Streaks, challenges, and variable rewards create habitual engagement. Competitors are doing this. NorthSouth Coffee has zero gamification. **Even basic streak mechanics could materially change retention.**

### Insight 6: Personalise the Experience
The app shows everyone the same content. Using purchase history to **personalise offers, recommendations, and messaging** would increase relevance and engagement.

### Insight 7: Fix the Basics
Birthday rewards and mobile ordering are table stakes. Their absence signals to customers that NorthSouth Coffee is behind the times. **These are hygiene factors, not differentiators.**

### Insight 8: Win Back the Lapsed 40%
There are 19,500 Ghost Members and 12,850 One-and-Done members with contact details. A **targeted re-engagement campaign** timed with the programme relaunch could recover a significant portion.

### Insight 9: Empower Baristas
Store staff are the front line but have no tools to drive loyalty engagement beyond sign-up. Give baristas **scripts, prompts, and in-store mechanics** to reinforce the programme.

### Insight 10: Reframe the Value Proposition
The programme is perceived as transactional ("spend money, eventually get a free drink"). It needs to feel like **membership in a community** with ongoing perks, not just a distant reward.

---

## 12. Data Limitations & Assumptions

| Limitation | Mitigation |
|-----------|-----------|
| All data is synthetic | Based on published industry benchmarks and realistic modelling |
| No real A/B test data | Recommendations based on documented industry best practices |
| Survey sample may not be representative | Sample stratified across segments to reduce bias |
| Competitive data is publicly available only | Sufficient for benchmarking purposes |
| Financial figures are estimates | Conservative estimates used; directional accuracy prioritised |

---

## 13. Appendix: Data Tables

### A1: Monthly Engagement Trend (Aug 2025 – Jan 2026)

| Month | Total Members | Active Members | Active Rate | Avg. Visits/Active | DAU |
|-------|--------------|----------------|-------------|-------------------|-----|
| Aug 2025 | 43,800 | 42,000 | 95.9% | 6.8 | 8,400 |
| Sep 2025 | 45,100 | 38,700 | 85.8% | 5.9 | 7,350 |
| Oct 2025 | 46,900 | 34,800 | 74.2% | 5.1 | 6,440 |
| Nov 2025 | 48,200 | 30,900 | 64.1% | 4.3 | 5,560 |
| Dec 2025 | 49,800 | 27,600 | 55.4% | 3.7 | 4,700 |
| Jan 2026 | 51,340 | 25,200 | 49.1% | 3.1 | 3,780 |

### A2: Segment Migration (6-Month Flow)

```
                Aug 2025                        Jan 2026
                ────────                        ────────
Power Brewers:   2,800  ──(90% retained)────▶    2,540
Steady Sippers:  8,400  ──(86% retained)────▶    7,200
Drifters:       14,200  ──(65% retained)────▶    9,250
One-and-Done:    8,600  ──(grew via churn)──▶   12,850
Ghost Members:  10,000  ──(grew via churn)──▶   19,500
```

### A3: NPS Scores by Segment

| Segment | NPS Score | Industry Benchmark |
|---------|-----------|-------------------|
| Power Brewers | +62 | — |
| Steady Sippers | +38 | — |
| Drifters | +8 | — |
| One-and-Done | -15 | — |
| Ghost Members | -41 | — |
| **Overall** | **-3** | **+15 (industry avg)** |

### A4: Points Economy Analysis

| Metric | Current Value | Competitive Benchmark |
|--------|--------------|----------------------|
| Points per £1 | 1 | 2–10 (varies) |
| Points for free drink | 50 | 25–50 (varies) |
| Effective reward rate | 2.0% | 4–8% |
| Avg. earned rewards per active member per month | 0.3 | 1.0–1.5 |
| Breakage rate (points never redeemed) | 71% | 20–35% |

---

*Report prepared by Riley the Researcher, Agent 01 of Team AWESOME.*
*All data is synthetic, generated for the purposes of this academic exercise.*

**STATUS: READY FOR DESIGNER**
