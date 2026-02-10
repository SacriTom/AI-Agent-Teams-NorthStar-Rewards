# Solution Design — NorthSouth Coffee Loyalty Programme

## Agent 02: Dana the Designer | Team AWESOME

**Date:** 2026-02-10
**Status:** READY FOR MAKER

---

## 1. Design Goals & Principles

### 1.1 Design Goals

Each goal traces directly to Riley's research findings:

| # | Design Goal | Research Finding (Source) | Target |
|---|-------------|-------------------------|--------|
| DG1 | Eliminate the "Free Drink Cliff" | Root Cause #1: 61% drop-off after sign-up bonus (Section 5) | Reduce cliff drop-off from 61% to 25% |
| DG2 | Create a compelling first-week experience | Root Cause #2: Zero communications in first 7 days (Section 5) | 60% of new members complete at least 2 onboarding actions in Week 1 |
| DG3 | Make rewards feel fast and attainable | Root Cause #3: 7-week time-to-reward vs. 2–3 weeks for competitors (Section 6) | First earned reward achievable within 2 weeks |
| DG4 | Give members a reason to progress | Root Cause #7: No tiers, no aspiration (Section 7) | 30% of active members reach Tier 2+ within 3 months |
| DG5 | Make the app worth opening daily | Root Cause #8: No gamification (Section 7) | Avg. app opens increase from 1.4 to 3.0/week |
| DG6 | Personalise the experience | Root Cause #4: Generic content for all users (Section 7) | 70% of offers shown are personalised |
| DG7 | Reach competitive feature parity | Root Cause #5: No mobile order, no birthday reward (Section 6) | Launch mobile ordering + birthday reward |
| DG8 | Win back lapsed members | Insight #8: 32,350 lapsed members with contact details (Section 4) | Re-activate 20% of Ghost/One-and-Done members |

### 1.2 Design Principles

| Principle | What It Means in Practice |
|-----------|--------------------------|
| **Quick wins first** | A member should feel rewarded within their first 3 visits, not after 7 weeks |
| **Progress is visible** | The app always shows what's next, how close you are, and what you'll unlock |
| **Surprise beats expectation** | Predictable rewards become wallpaper; unexpected delights create stories |
| **Simple to understand, deep to explore** | The core mechanic fits in one sentence; depth comes from optional challenges |
| **Earned, not bought** | Status comes from engagement, not just spending |

---

## 2. Programme Structure: "NorthStar Rewards"

### 2.1 Programme Rebrand

**Old name:** BeanPoints
**New name:** NorthStar Rewards
**Tagline:** *"Every sip gets you closer."*

**Rationale:** "BeanPoints" is generic and transactional. "NorthStar" plays on the brand name (NorthSouth), evokes aspiration and direction, and positions the programme as a journey rather than a transaction.

> **Research link:** Insight #10 — Reframe the value proposition from transactional to community/journey.

### 2.2 Points Economy Redesign

| Parameter | Old (BeanPoints) | New (NorthStar Rewards) | Rationale |
|-----------|------------------|------------------------|-----------|
| Points currency | "Points" | "Stars" | Aligns with NorthStar branding; feels more premium |
| Base earning rate | 1 pt / £1 | 4 Stars / £1 | Higher numbers feel faster; psychologically more rewarding |
| Bonus earning (Tier 2) | N/A | 5 Stars / £1 | Tier incentive |
| Bonus earning (Tier 3) | N/A | 6 Stars / £1 | Top tier reward |
| First reward threshold | 50 pts (= £50 spend) | 30 Stars (= £7.50 spend) | Achievable in ~2 visits; bridges the cliff |
| Mid reward | N/A | 60 Stars (= £15 spend) | ~3–4 visits |
| Premium reward | N/A | 120 Stars (= £30 spend) | ~7 visits |
| Effective reward rate | 2.0% | 6.5% (avg across tiers) | Competitive with industry 4–8% range |

> **Research link:** Root Cause #1 (empty middle), Root Cause #3 (uncompetitive structure), Appendix A4 (points economy benchmarks).

### 2.3 Tier System

Three tiers based on Stars earned in a rolling 3-month period:

| Tier | Name | Requirement (per 3 months) | % of Members (projected) | Perks |
|------|------|--------------------------|-------------------------|-------|
| 1 | **Explorer** | 0+ Stars (all members) | 60% | Base earning (4★/£1), standard rewards catalogue, birthday drink |
| 2 | **Regular** | 150+ Stars (~£37.50 / ~9 visits) | 28% | 5★/£1 earning, monthly bonus challenge, free size upgrade, priority mobile order |
| 3 | **Connoisseur** | 400+ Stars (~£100 / ~24 visits) | 12% | 6★/£1 earning, weekly surprise reward, free drink on tier entry, exclusive seasonal drinks early access, "Connoisseur" badge in-app |

**Tier design rationale:**
- **Explorer** is the default — everyone starts here, no one feels "bottom tier"
- **Regular** is achievable for anyone who visits ~3x/week for a month — this captures Drifters and pulls them up
- **Connoisseur** is aspirational but reachable for Steady Sippers; Power Brewers will hit it easily and feel recognised

> **Research link:** Root Cause #7 (flat programme), Segment D quote ("my best customer gets the same treatment"), Segment E quote ("I've maxed everything out").

### 2.4 Rewards Catalogue

| Stars | Reward | Category | Notes |
|-------|--------|----------|-------|
| 30 | Free baked good (muffin, croissant, cookie) | Quick Win | Achievable in ~2 visits; bridges the cliff |
| 60 | Free standard drink (any size) | Core Reward | Current threshold cut from £50 to £15 spend |
| 90 | Free premium drink (seasonal/specialty) | Upgrade | Encourages trial of higher-margin items |
| 120 | Free drink + food combo | Combo | Higher-value reward for sustained engagement |
| 200 | "Barista's Choice" mystery reward | Surprise | Variable reward — could be any item; creates anticipation |
| 300 | NorthSouth Coffee branded reusable cup | Merch | Physical item with social signalling value |
| 500 | "Coffee Masterclass" experience (in-store tasting event) | Experiential | Top-tier experiential reward; builds community |

> **Research link:** Root Cause #9 (limited reward catalogue — 89% just free drink), Insight #3 (faster and more varied rewards).

---

## 3. Customer Journey Map (To-Be)

### 3.1 The New Member Journey: First 30 Days

This is the critical period. The design goal is to turn a "free drink grab" into a habit.

```
DAY 0: SIGN UP
├─ Welcome screen: "Welcome to NorthStar Rewards! Here's your free drink 🎉"
├─ Immediately show: "Your Welcome Week has started — 3 bonus rewards in 7 days"
├─ Prompt: Enable push notifications (clear value: "So we can tell you about your rewards")
├─ Prompt: Set your birthday (clear value: "Free birthday drink on us!")
├─ Prompt: Choose your "usual" drink (begins personalisation)
└─ App state: Shows Welcome Week progress tracker (0/3)

DAY 1: FIRST VISIT (Redeem free drink)
├─ Barista scans app → Sign-up drink redeemed
├─ App shows: "Nice! You just earned 4 Stars from your next item. Visit again by Day 3 for a bonus!"
├─ Welcome Week Challenge 1 unlocked: "Come back within 48 hours → earn 15 bonus Stars"
├─ Push notification scheduled for Day 2 morning: "Your bonus Stars are waiting ☕"
└─ App state: Welcome Week tracker (1/3)

DAY 2-3: SECOND VISIT (The critical moment)
├─ Customer returns → purchases → earns Stars + 15 bonus Stars from Challenge 1
├─ App celebration: "You're on a 2-visit streak! Keep it going for even more Stars"
├─ Welcome Week Challenge 2 unlocked: "Try a food item → earn 20 bonus Stars"
├─ Running total shown prominently: "You have 39 Stars — just 21 away from a free baked good!"
└─ App state: Welcome Week tracker (2/3)

DAY 4-7: THIRD VISIT (Habit formation)
├─ Customer tries a food item → earns Stars + 20 bonus Stars from Challenge 2
├─ App: "Welcome Week COMPLETE! 🎉 You've earned 75 bonus Stars"
├─ Surprise reward: "As a Welcome Week graduate, here's a mystery bonus: free size upgrade on your next visit"
├─ First earned reward now reachable or already earned (30 Stars for free baked good)
├─ Transition: Welcome Week challenges replaced by ongoing Weekly Challenges
└─ App state: Welcome Week complete badge earned

DAY 8-14: BUILDING THE HABIT
├─ First Weekly Challenge appears: "Visit 3 times this week → earn 25 bonus Stars"
├─ Streak counter visible: "You're on a [X]-day streak!"
├─ Personalised recommendation appears based on purchase history
├─ If no visit by Day 10: Push notification with personalised nudge
└─ By Day 14: Target is first earned reward redeemed

DAY 15-30: ESTABLISHING ROUTINE
├─ Weekly Challenges continue (new each Monday)
├─ Tier progress bar appears: "X Stars to Regular tier"
├─ "Invite a friend" feature unlocked (both earn 30 bonus Stars)
├─ Monthly summary: "This month you earned X Stars, redeemed Y rewards, and saved £Z"
└─ If engagement dips: Automated "We miss you" with a specific, personalised offer
```

> **Research link:** Root Cause #1 (empty middle), Root Cause #2 (no onboarding), Section 8.2 (Ghost Member journey showing zero touchpoints in Days 2–6).

### 3.2 Ongoing Engagement Journey (Day 31+)

| Touchpoint | Frequency | Mechanic | Purpose |
|-----------|-----------|----------|---------|
| Weekly Challenge | Weekly (Mon) | "Visit 3x this week" / "Try a new drink" / "Visit before 9am" | Habitual engagement |
| Streak Reward | Daily | Bonus Stars for consecutive-day visits | Habit formation (loss aversion) |
| Surprise Reward | Random (~monthly) | Unexpected free item or bonus Stars | Variable reward (dopamine) |
| Tier Progress | Ongoing | Progress bar toward next tier | Aspiration, goal gradient |
| Birthday Reward | Annual | Free drink + treat + double Stars for the day | Emotional connection |
| Seasonal Challenge | Quarterly | "Try all 3 autumn drinks → earn 100 bonus Stars" | Product discovery |
| Friend Referral Reward | Ongoing | Both earn 30 Stars when friend signs up and visits | Growth mechanic |
| Monthly Summary | Monthly | Personalised stats, savings, recommendations | Reflection, value reinforcement |

### 3.3 Segment-Specific Journeys

| Segment | Primary Design Goal | Key Mechanic |
|---------|-------------------|--------------|
| **Ghost Members** (win-back) | Get them to open the app and visit once | "We've changed everything — here's 50 Stars to start fresh" |
| **One-and-Done** (win-back) | Show the programme is now worth it | "Rewards are 3x faster now. Your first one is just 2 visits away" |
| **Drifters** (retain & upgrade) | Give a reason to choose NorthSouth over the nearest competitor | Weekly Challenges + tier progress toward Regular status |
| **Steady Sippers** (deepen & reward) | Recognise loyalty, drive tier progression | Auto-upgrade to Regular tier based on history; progress toward Connoisseur |
| **Power Brewers** (delight & advocate) | Make them feel like VIPs, turn them into ambassadors | Connoisseur tier perks, early access, experiential rewards, referral program |

> **Research link:** Section 4 (full segment profiles), each segment's defining quote and characteristic.

---

## 4. App Feature Specifications

### 4.1 Feature List

| # | Feature | Priority | Addresses | New/Modified |
|---|---------|----------|-----------|-------------|
| F1 | **NorthStar Home Screen** | Must | DG5 (daily engagement) | New |
| F2 | **Welcome Week Onboarding** | Must | DG1 (cliff), DG2 (first week) | New |
| F3 | **Stars & Rewards Dashboard** | Must | DG3 (fast rewards) | Modified |
| F4 | **Tier Progress System** | Must | DG4 (progression) | New |
| F5 | **Weekly Challenges** | Must | DG5 (daily engagement) | New |
| F6 | **Streak Tracker** | Must | DG5 (daily engagement) | New |
| F7 | **Mobile Ordering** | Must | DG7 (feature parity) | New |
| F8 | **Birthday Rewards** | Must | DG7 (feature parity) | New |
| F9 | **Personalised Recommendations** | Should | DG6 (personalisation) | New |
| F10 | **Push Notification Engine** | Should | DG2 (onboarding), DG5 | Modified |
| F11 | **Friend Referral System** | Should | DG8 (growth) | New |
| F12 | **Monthly Summary / Stats** | Could | DG5 (engagement) | New |
| F13 | **Surprise Reward System** | Could | DG5 (engagement) | New |
| F14 | **Seasonal Challenge Events** | Could | DG5 (engagement) | New |
| F15 | **Achievement Badges** | Won't (v1) | — | Deferred to v2 |

### 4.2 Screen-by-Screen Specifications

#### F1: NorthStar Home Screen

**Purpose:** Replace the static points balance screen with a dynamic, personalised hub that gives members a reason to open the app daily.

**Layout (top to bottom):**

```
┌─────────────────────────────────────────┐
│  Hi [Name]! ☕                     ⚙️  │
│  You're an [Explorer/Regular/Connoisseur]│
├─────────────────────────────────────────┤
│  ⭐ 47 Stars                            │
│  ████████████░░░░  13 more to free drink │
│  [View All Rewards →]                    │
├─────────────────────────────────────────┤
│  🔥 Streak: 4 days                      │
│  "Visit tomorrow to keep it going!"     │
├─────────────────────────────────────────┤
│  📋 This Week's Challenge               │
│  "Visit 3 times → earn 25 bonus Stars"  │
│  Progress: ██░ (2/3)                    │
├─────────────────────────────────────────┤
│  💡 For You                             │
│  "Try the new Oat Milk Latte — 2x Stars │
│   this week"                            │
├─────────────────────────────────────────┤
│  [Order Ahead]  [Scan to Pay]  [Stores] │
└─────────────────────────────────────────┘
```

**Key design decisions:**
- Stars balance and next reward are always prominent (goal gradient effect)
- Streak counter uses loss aversion ("keep it going")
- Challenge creates a weekly mission
- "For You" section is personalised based on purchase history
- Three primary CTAs at the bottom drive transactional behaviour

#### F2: Welcome Week Onboarding

**Purpose:** Replace the current "here's your free drink, goodbye" with a structured 7-day engagement sequence.

**Mechanics:**
- 3 progressive challenges over 7 days (detailed in Section 3.1)
- Visual tracker showing progress (0/3, 1/3, 2/3, 3/3)
- Escalating bonus Stars: 15 → 20 → 40 (= 75 total bonus Stars)
- Completion celebration + surprise bonus reward
- If not completed by Day 7: extends to Day 10 with reminder

**Screen elements:**
- Welcome Week badge at top of home screen (Days 0–7)
- Challenge card with clear action and reward
- Countdown timer ("X days left in your Welcome Week")
- Celebration animation on completion

#### F3: Stars & Rewards Dashboard

**Purpose:** Show a rich, varied rewards catalogue that makes earning feel exciting.

**Layout:**
```
┌──────────────────────────────────────────┐
│  Your Stars: ⭐ 47                       │
│                                          │
│  🔓 AVAILABLE NOW                        │
│  ┌──────┐ ┌──────┐                       │
│  │ 30★  │ │ 60★  │                       │
│  │Pastry│ │Drink │                       │
│  │ READY│ │13 more│                      │
│  └──────┘ └──────┘                       │
│                                          │
│  🔒 KEEP GOING                           │
│  ┌──────┐ ┌──────┐ ┌──────┐             │
│  │ 90★  │ │120★  │ │200★  │             │
│  │Prem. │ │Combo │ │Mystery│             │
│  │43 more││73 more││153more│             │
│  └──────┘ └──────┘ └──────┘             │
│                                          │
│  🏆 ELITE REWARDS                        │
│  ┌──────┐ ┌──────┐                       │
│  │ 300★ │ │ 500★ │                       │
│  │ Cup  │ │Master│                       │
│  │ class│ │ class│                       │
│  └──────┘ └──────┘                       │
└──────────────────────────────────────────┘
```

#### F5: Weekly Challenges

**Purpose:** Create a recurring reason to engage with the app and visit stores.

**Challenge types (rotating weekly):**
| Challenge | Action | Reward |
|-----------|--------|--------|
| Frequency | "Visit 3 times this week" | 25 bonus Stars |
| Discovery | "Try a drink you've never ordered" | 20 bonus Stars |
| Time-based | "Visit before 9am twice" | 20 bonus Stars |
| Upsell | "Add a food item to your order" | 15 bonus Stars |
| Social | "Bring a friend who scans their app" | 30 bonus Stars (each) |
| Seasonal | "Try the [seasonal special]" | 30 bonus Stars |

**Rules:**
- New challenge every Monday at 6am
- Only one active challenge at a time (simplicity)
- Challenge difficulty scales with tier (harder for Connoisseur, bigger rewards)
- Missed challenges roll over as "Last Chance" on Saturday

#### F6: Streak Tracker

**Purpose:** Use loss aversion to drive daily visit habits.

**Mechanics:**
- Streak counts consecutive days with a purchase
- Streak milestones earn bonus Stars:
  - 3-day streak: 10 bonus Stars
  - 7-day streak: 30 bonus Stars + "Week Warrior" badge
  - 14-day streak: 75 bonus Stars
  - 30-day streak: 150 bonus Stars + free premium drink
- Missing one day resets the streak (with a "Streak Saver" — 1 free pass per month for Regular+)
- Streak is prominently displayed on home screen with fire emoji animation

> **Research link:** Root Cause #8 (no gamification), competitive gap vs. Dunkin' streaks.

#### F7: Mobile Ordering

**Purpose:** Remove friction and match competitor functionality.

**Scope (v1):**
- Select store, browse menu, customise drink, pay via app
- Estimated ready time shown
- Push notification when order is ready
- Stars earned automatically
- Regular and Connoisseur tiers get "priority queue" (orders prepared first)

> **Research link:** Root Cause #5 (18% of survey respondents want mobile ordering, 18/24 store managers report weekly requests).

#### F8: Birthday Rewards

**Purpose:** Low-cost emotional touchpoint competitors all offer.

**Mechanics:**
- Free drink (any size, any type) on birthday
- Double Stars on all purchases for birthday week
- Personalised push notification: "Happy Birthday [Name]! 🎂 Your free drink is waiting"
- Requires birthday set in profile (prompted during onboarding)

> **Research link:** Root Cause #5 (birthday reward gap), survey feedback (11% specifically asked for birthday perks).

---

## 5. Gamification & Retention Mechanics

### 5.1 Behavioural Science Framework

Each mechanic is grounded in a proven psychological principle:

| Mechanic | Psychological Principle | How It Works in NorthStar |
|----------|------------------------|--------------------------|
| Welcome Week | **Goal gradient effect** — effort increases as you approach a goal | 3 challenges with visible progress bar (0/3 → 3/3) |
| Streak Tracker | **Loss aversion** — losing a streak feels worse than gaining one | "4-day streak! Visit tomorrow to keep it going" |
| Weekly Challenges | **Variable ratio reinforcement** — unpredictable rewards are more engaging | Different challenge each week; can't predict what's next |
| Surprise Rewards | **Variable reward schedule** — random rewards create anticipation | ~Monthly random bonus: "Surprise! Free pastry on us today" |
| Tier Progression | **Endowed progress effect** — showing existing progress increases motivation | "You're 65% of the way to Regular tier" |
| Referral Rewards | **Social proof** — people follow what others do | "47 of your friends are on NorthStar Rewards" |
| Monthly Summary | **Investment effect** — showing accumulated value increases switching cost | "This month you saved £12.40 and earned 3 rewards" |
| Birthday Reward | **Reciprocity** — a gift creates a desire to reciprocate | Free drink creates goodwill and a visit occasion |

### 5.2 Anti-Churn Triggers

Automated interventions when the system detects early warning signals:

| Signal | Trigger | Action | Timing |
|--------|---------|--------|--------|
| Streak break | No visit for 2 consecutive days (had active streak) | Push: "Your streak isn't lost yet! Visit today to save it" | Day 2 of inactivity, 10am |
| Weekly challenge abandoned | Challenge not started by Thursday | Push: "3 days left! Your 25 bonus Stars are waiting" | Thursday 11am |
| Visit frequency declining | 30% fewer visits than prior 2-week average | In-app: Personalised offer ("Double Stars on your usual this week") | On next app open |
| No visit for 7 days | No transaction in 7 days (was active) | Email: "We saved your favourite spot" + bonus Stars offer | Day 7, 9am |
| No visit for 14 days | No transaction in 14 days | Push + Email: Escalated offer (free item) | Day 14 |
| No visit for 30 days | Entering churn zone | Final re-engagement: "Here's 30 Stars on us — don't let them expire" | Day 30 |

> **Research link:** Root Cause #6 (poor notification strategy — 12% opt-in, no smart timing, no behavioural triggers).

---

## 6. Personalisation Engine

### 6.1 Personalisation Inputs

| Data Point | Source | Usage |
|-----------|--------|-------|
| Purchase history | Transaction log | Recommend favourite drinks; suggest new ones based on flavour profile |
| Visit time patterns | Transaction timestamps | Send notifications at customer's usual visit time |
| Visit frequency | Transaction frequency | Calibrate challenge difficulty to behaviour |
| Reward preferences | Redemption history | Show most relevant rewards first |
| Location | Store visits | Show nearest store; localised promotions |
| Tier | Programme data | Tier-appropriate challenges and messaging |

### 6.2 Personalisation Outputs

| Feature | Personalisation | Example |
|---------|----------------|---------|
| Home screen "For You" | Product recommendation based on history + novelty | "You love lattes — have you tried the Oat Milk Latte?" |
| Push notifications | Timed to individual visit patterns | Push at 7:15am for someone who usually visits at 7:30am |
| Challenge difficulty | Scaled to current behaviour | Casual visitor: "Visit 2x this week"; Power Brewer: "Visit 5x" |
| Rewards highlight | Most relevant reward shown first | Pastry-buyer sees food rewards first |
| Re-engagement offers | Based on favourite items | "Your usual Flat White is calling — double Stars today" |

> **Research link:** Root Cause #4 (no personalisation), survey feedback (9% say "the app doesn't know anything about me").

---

## 7. Success Metrics & KPI Targets

### 7.1 Primary KPIs

| KPI | Current (As-Is) | Target (To-Be, 6 months) | Target (12 months) | Measurement |
|-----|-----------------|--------------------------|---------------------|-------------|
| Active members (30-day) | 25,200 (49.1%) | 35,000 (65%) | 42,000 (75%) | Monthly |
| Day-7 return rate (new members) | 35.9% | 55% | 65% | Weekly cohort |
| Day-30 return rate (new members) | 23.6% | 40% | 50% | Monthly cohort |
| Free Drink Cliff drop-off | 61% | 35% | 25% | Weekly cohort |
| Avg. visits per active member/month | 3.1 | 5.0 | 6.5 | Monthly |
| NPS score | -3 | +15 | +25 | Quarterly |
| DAU | 3,780 | 6,500 | 9,000 | Daily |
| Loyalty revenue (monthly) | £793,800 | £1,100,000 | £1,350,000 | Monthly |

### 7.2 Secondary KPIs

| KPI | Target (6 months) | Measurement |
|-----|-------------------|-------------|
| Welcome Week completion rate | 55% | Weekly |
| Weekly Challenge participation | 40% of active members | Weekly |
| Push notification opt-in rate | 45% (from 12%) | Monthly |
| Avg. streak length | 4.5 days | Monthly |
| Tier distribution: Regular+ | 30% of active | Monthly |
| Referral sign-ups | 5,000 | Cumulative |
| Mobile order adoption | 20% of transactions | Monthly |
| Birthday reward redemption rate | 70% | Monthly |
| Ghost Member re-activation rate | 20% (3,900 members) | Post-campaign |
| One-and-Done re-activation rate | 25% (3,213 members) | Post-campaign |

### 7.3 Financial Targets

| Metric | Target (12 months) |
|--------|-------------------|
| Incremental monthly revenue from programme improvements | +£550,000/month |
| Annualised revenue recovery | £6,600,000 of the £8.6M at risk |
| Programme ROI (incremental revenue / programme investment) | 8x |
| Customer lifetime value increase (loyalty members) | +35% |

> **Research link:** Section 10 (financial impact — £8.6M at risk, 17.5x retention ROI).

---

## 8. Implementation Priorities (MoSCoW)

### Must Have (Launch — Month 1)

These are required for the relaunch. Without them, the programme doesn't solve the core problem.

| # | Feature | Addresses | Effort |
|---|---------|-----------|--------|
| 1 | New points economy (4★/£1, lower thresholds) | Free Drink Cliff | Medium |
| 2 | Welcome Week onboarding (3 challenges) | Onboarding gap | Medium |
| 3 | Expanded rewards catalogue (7 tiers) | Reward variety | Low |
| 4 | Tier system (Explorer / Regular / Connoisseur) | Aspiration gap | Medium |
| 5 | Streak tracker | Gamification gap | Low |
| 6 | Weekly Challenges (basic — 3 challenge types) | Engagement gap | Medium |
| 7 | Birthday reward | Hygiene feature gap | Low |
| 8 | Push notification improvements (onboarding sequence + opt-in redesign) | Notification gap | Medium |
| 9 | Redesigned home screen | App engagement | High |
| 10 | Re-engagement campaign for lapsed members | Win-back | Medium (Casey) |

### Should Have (Month 2–3)

Important for sustained engagement but can follow the initial launch.

| # | Feature | Addresses | Effort |
|---|---------|-----------|--------|
| 11 | Mobile ordering (v1) | Feature parity | High |
| 12 | Personalised recommendations | Personalisation gap | Medium |
| 13 | Anti-churn trigger system | Retention | Medium |
| 14 | Friend referral system | Growth | Medium |
| 15 | Weekly Challenges (expanded — 6 types) | Engagement depth | Low |

### Could Have (Month 4–6)

Nice additions that deepen engagement.

| # | Feature | Addresses | Effort |
|---|---------|-----------|--------|
| 16 | Surprise reward system (random drops) | Delight | Low |
| 17 | Seasonal challenge events | Engagement variety | Low |
| 18 | Monthly summary / stats screen | Value reinforcement | Low |
| 19 | "Barista's Choice" mystery reward | Reward variety | Low |
| 20 | Coffee Masterclass booking (experiential reward) | Community | Medium |

### Won't Have (v1 — Deferred)

| # | Feature | Reason |
|---|---------|--------|
| 21 | Achievement badges system | Non-essential gamification; complexity without proven ROI |
| 22 | Social feed / community | Requires moderation infrastructure; explore in v2 |
| 23 | Subscription tier (Pret model) | Different business model; evaluate after programme stabilises |
| 24 | AI chatbot in app | Overengineering for current needs |

---

## 9. Data Model Requirements (For Max)

Dana specifies the following entities Max should build:

| Entity | Key Fields | Relationships |
|--------|-----------|---------------|
| **Member** | id, name, email, phone, birthday, tier, total_stars, current_streak, sign_up_date, home_store | Has many: Transactions, Rewards, Challenges |
| **Transaction** | id, member_id, store_id, amount, stars_earned, bonus_stars, timestamp | Belongs to: Member, Store |
| **Reward** | id, name, stars_cost, category, description, is_active | Has many: Redemptions |
| **Redemption** | id, member_id, reward_id, redeemed_at, store_id | Belongs to: Member, Reward |
| **Challenge** | id, type, title, description, target, bonus_stars, start_date, end_date | Has many: ChallengeProgress |
| **ChallengeProgress** | id, member_id, challenge_id, progress, completed, completed_at | Belongs to: Member, Challenge |
| **Streak** | id, member_id, current_length, longest_length, last_visit_date, saver_used | Belongs to: Member |
| **Tier** | id, name, min_stars, earning_multiplier, perks | Has many: Members |
| **Store** | id, name, location, region | Has many: Transactions |
| **Notification** | id, member_id, type, message, sent_at, opened, trigger | Belongs to: Member |

---

## 10. Risk Considerations

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|-----------|
| Over-generous rewards erode margins | Medium | High | Model economics carefully; start conservative and adjust |
| Existing members feel "reset" unfairly | Medium | Medium | Convert existing BeanPoints to Stars at favourable rate (1:4) |
| Mobile ordering technical complexity | Medium | Medium | Phase into "Should Have" — don't block launch |
| Gamification feels gimmicky | Low | Medium | Ground all mechanics in genuine value, not just badges |
| Baristas overwhelmed by programme complexity | Medium | Medium | Casey's in-store playbook + training programme |

---

## 11. Design Traceability Matrix

Every design element traces back to Riley's research:

| Design Element | Research Source | Section |
|---------------|---------------|---------|
| Welcome Week | Root Cause #1 (empty middle), #2 (no onboarding) | Sec 7.1 |
| 4★/£1 earning rate | Root Cause #3 (uncompetitive), Appendix A4 | Sec 7.1 |
| 30-Star first reward | Root Cause #1 (61% cliff drop-off) | Sec 5 |
| 3-tier system | Root Cause #7 (flat programme), Segment D & E quotes | Sec 7.1 |
| Streak tracker | Root Cause #8 (no gamification), competitive gap | Sec 6.2 |
| Weekly Challenges | Root Cause #8, Dunkin'/Starbucks competitive data | Sec 6.1 |
| Mobile ordering | Root Cause #5, survey (18%), managers (18/24) | Sec 6.2 |
| Birthday reward | Root Cause #5, survey (11%), competitive gap | Sec 6.2 |
| Personalisation engine | Root Cause #4 (generic content), survey (9%) | Sec 7.1 |
| Re-engagement campaign | Insight #8, 32,350 lapsed members | Sec 4 |
| Surprise rewards | Root Cause #8 (no variable rewards) | Sec 7.1 |
| Expanded catalogue | Root Cause #9 (89% just free drink) | Sec 3.3 |
| Anti-churn triggers | Root Cause #6 (poor notifications) | Sec 7.1 |
| Barista enablement | Insight #9 (store managers feedback) | Sec 9.1 |
| Programme rebrand | Insight #10 (transactional perception) | Sec 9.2 |

---

*Solution design prepared by Dana the Designer, Agent 02 of Team AWESOME.*
*All design decisions are grounded in Riley's research findings (outputs/01_research_report.md).*

**STATUS: READY FOR MAKER**
