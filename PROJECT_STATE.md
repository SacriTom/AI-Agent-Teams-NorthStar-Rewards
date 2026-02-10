# PROJECT STATE — Team AWESOME

## NorthSouth Coffee Loyalty Programme Recovery

---

## Project Overview

| Field | Detail |
|-------|--------|
| **Client** | NorthSouth Coffee (hypothetical) |
| **Problem** | Loyalty programme engagement dropped 40% in 6 months |
| **Root symptom** | Customers sign up but stop using the app after their first free drink |
| **Scale** | 120 locations |
| **Team** | Team AWESOME (5-agent sequential workflow) |
| **Approach** | Research → Design → Build → Communicate → Manage |

---

## Phase Tracker

| # | Phase | Agent | Status | Started | Completed | Notes |
|---|-------|-------|--------|---------|-----------|-------|
| 1 | Discovery (As-Is) | Riley the Researcher | `COMPLETE` | 2026-02-10 | 2026-02-10 | Research report delivered with synthetic data, 5 customer segments, root cause analysis, and competitive benchmarking |
| 2 | Solution Design (To-Be) | Dana the Designer | `COMPLETE` | 2026-02-10 | 2026-02-10 | Solution design delivered: "NorthStar Rewards" programme with 3 tiers, 7-tier rewards catalogue, Welcome Week onboarding, gamification mechanics, and full MoSCoW prioritisation |
| 3 | Technical Build (Do It) | Max the Maker | `COMPLETE` | 2026-02-10 | 2026-02-10 | 4 Python files + 2 docs delivered. All code runs. 90-day simulation shows +79% visits, +81% revenue, +943% reward engagement. |
| 4 | Communications (Share It) | Casey the Communicator | `COMPLETE` | 2026-02-10 | 2026-02-10 | 9 deliverables: launch strategy, messaging framework, re-engagement campaign ("The Comeback"), 4 template sets (email, push, in-app, SMS), in-store playbook, 90-day content calendar |
| 5 | Manager Review (Check It) | Morgan the Manager | `COMPLETE` | 2026-02-10 | 2026-02-10 | Final report delivered. Quality: 9.0/10 overall. Coherence: Excellent (10/10 across all phase transitions). 3 open risks noted. 15 real-world implementation recommendations. |

| 6 | PDF Report Generation | Morgan the Manager | `COMPLETE` | 2026-02-10 | 2026-02-10 | 18-page PDF report generated via generate_report.py using fpdf2. Covers all 5 phases, coherence analysis, risks, recommendations, retrospective. |
| 7 | Web Dashboard & GitHub Pages | Morgan the Manager | `COMPLETE` | 2026-02-10 | 2026-02-10 | Flask dashboard (dashboard.py) for local use. Static site generator (build_site.py) produces self-contained docs/index.html (414 KB) with JS simulation for GitHub Pages deployment. |

**Overall Status:** `COMPLETE` | **All 5 phases + post-project deliverables complete.**

---

## Workflow Diagram

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   RILEY     │───▶│    DANA     │───▶│    MAX      │───▶│   CASEY     │───▶│   MORGAN    │
│ Researcher  │    │  Designer   │    │   Maker     │    │   Comms     │    │  Manager    │
│ "As-Is"     │    │  "To-Be"    │    │  "Do It"    │    │ "Share It"  │    │ "Check It"  │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
     Phase 1            Phase 2            Phase 3            Phase 4            Phase 5
```

---

## Deliverables Registry

| # | Deliverable | Location | Status |
|---|-------------|----------|--------|
| 1 | Research Report | `outputs/01_research_report.md` | **Complete** |
| 2 | Solution Design Document | `outputs/02_solution_design.md` | **Complete** |
| 3 | Loyalty Engine Code | `outputs/03_technical_build/loyalty_engine.py` | **Complete** |
| 4 | Data Models | `outputs/03_technical_build/data_models.py` | **Complete** |
| 5 | Challenge System | `outputs/03_technical_build/challenge_system.py` | **Complete** |
| 6 | Customer Simulation | `outputs/03_technical_build/customer_simulation.py` | **Complete** |
| 7 | Dashboard Spec | `outputs/03_technical_build/dashboard_spec.md` | **Complete** |
| 8 | Implementation Summary | `outputs/03_technical_build/implementation_summary.md` | **Complete** |
| 9 | Launch Strategy | `outputs/04_communications/launch_strategy.md` | **Complete** |
| 10 | Messaging Framework | `outputs/04_communications/messaging_framework.md` | **Complete** |
| 11 | Re-engagement Campaign | `outputs/04_communications/re_engagement_campaign.md` | **Complete** |
| 12 | Communication Templates | `outputs/04_communications/templates/` | **Complete** (4 files) |
| 13 | In-Store Playbook | `outputs/04_communications/in_store_playbook.md` | **Complete** |
| 14 | Content Calendar | `outputs/04_communications/content_calendar.md` | **Complete** |
| 15 | Manager's Report | `outputs/05_manager_report.md` | **Complete** |
| 16 | PDF Project Report | `outputs/Team_AWESOME_Project_Report.pdf` | **Complete** |
| 17 | PDF Report Generator | `generate_report.py` | **Complete** |
| 18 | Flask Dashboard (local) | `dashboard.py` | **Complete** |
| 19 | Static Site Generator | `build_site.py` | **Complete** |
| 20 | GitHub Pages Site | `docs/index.html` | **Complete** |
| 21 | GitHub Pages PDF | `docs/Team_AWESOME_Project_Report.pdf` | **Complete** |

---

## Decision Log

| # | Date | Decision | Made By | Rationale |
|---|------|----------|---------|-----------|
| 1 | 2026-02-10 | Use synthetic data based on published industry benchmarks | Riley | No real data available; ensures realism and credibility |
| 2 | 2026-02-10 | Define 5 customer segments (Ghost, One-and-Done, Drifter, Steady, Power) | Riley | Behavioural clustering reveals distinct engagement patterns requiring different strategies |
| 3 | 2026-02-10 | Identify "Free Drink Cliff" as primary root cause (61% drop-off) | Riley | Quantitative churn funnel analysis shows largest single drop-off point |
| 4 | 2026-02-10 | Rank 10 root causes by impact score | Riley | Provides prioritised action list for Designer |
| 5 | 2026-02-10 | Rebrand programme from "BeanPoints" to "NorthStar Rewards" | Dana | Shift from transactional to aspirational positioning; plays on brand name |
| 6 | 2026-02-10 | Adopt 4 Stars/£1 earning rate with 30-Star first reward | Dana | Reduces time-to-first-reward from 7 weeks to ~2 visits; competitive parity |
| 7 | 2026-02-10 | Implement 3-tier system (Explorer/Regular/Connoisseur) | Dana | Addresses flat programme gap; creates aspiration for all segments |
| 8 | 2026-02-10 | Design "Welcome Week" 7-day onboarding with 3 escalating challenges | Dana | Directly addresses 61% cliff drop-off and zero-comms onboarding gap |
| 9 | 2026-02-10 | Defer mobile ordering to "Should Have" (Month 2–3) | Dana | High effort; must not block programme relaunch |
| 10 | 2026-02-10 | Use MoSCoW prioritisation: 10 Must, 5 Should, 5 Could, 4 Won't | Dana | Ensures focused launch with clear phasing |
| 11 | 2026-02-10 | Use Python dataclasses (not ORM) for prototype models | Max | Clean, portable, no external dependencies; easy to map to production ORM |
| 12 | 2026-02-10 | Probabilistic simulation model with seed=42 | Max | Realistic stochastic behaviour with reproducible results |
| 13 | 2026-02-10 | Defer mobile ordering, ML personalisation to production | Max | Require infrastructure integration beyond prototype scope |
| 14 | 2026-02-10 | Name re-engagement campaign "The Comeback" with 50 bonus Stars offer | Casey | Compelling hook; 50 Stars = instant reward to drive re-activation |
| 15 | 2026-02-10 | 3-phase rollout: Tease (T-14), Launch (T-Day), Sustain (T+15–90) | Casey | Builds anticipation, maximises launch impact, ensures long-term engagement |
| 16 | 2026-02-10 | Stagger launch day emails by segment (Power/Steady first, Ghost last) | Casey | Prevents server overload; seeds positive buzz before reaching lapsed members |
| 17 | 2026-02-10 | Use fpdf2 for PDF report generation | Morgan | Lightweight, pure Python, no LaTeX dependency; installed on user system |
| 18 | 2026-02-10 | Build Flask dashboard for local interactive use | Morgan | Enables running Python scripts from browser; markdown rendering; PDF download |
| 19 | 2026-02-10 | Build static site generator for GitHub Pages | Morgan | Single self-contained HTML (414 KB); no server needed; JS port of simulation for browser interactivity |
| 20 | 2026-02-10 | Port customer simulation to JavaScript | Morgan | Allows anyone with the link to run the simulation interactively without Python |

---

## Risk Register

| # | Risk | Likelihood | Impact | Mitigation | Status |
|---|------|-----------|--------|------------|--------|
| 1 | Synthetic data may not reflect real-world patterns | Medium | Medium | Base on published industry benchmarks | Open |
| 2 | Solution may over-engineer for a hypothetical scenario | Medium | Low | Keep scope practical and implementable | Open |
| 3 | Communications may promise features not in the build | Low | High | Morgan's coherence check in Phase 5 | Open |

---

## Key Metrics (To Be Populated by Riley)

| Metric | Current (As-Is) | Target (To-Be) | Actual |
|--------|-----------------|-----------------|--------|
| Loyalty programme active users | 25,200 (49.1%) | 35,000 (65%) @ 6mo; 42,000 (75%) @ 12mo | — |
| Day-7 return rate (new members) | 35.9% | 55% @ 6mo; 65% @ 12mo | — |
| Day-30 return rate (new members) | 23.6% | 40% @ 6mo; 50% @ 12mo | — |
| Monthly redemption rate (earned rewards) | 22.4% ever earned | 45% @ 6mo | — |
| Average visits per member/month | 3.1 (active only) | 5.0 @ 6mo; 6.5 @ 12mo | — |
| NPS score | -3 (industry avg: +15) | +15 @ 6mo; +25 @ 12mo | — |

---

## Changelog

| Date | Phase | Update |
|------|-------|--------|
| 2026-02-10 | Setup | Project initialised. Team AWESOME assembled. Agent personas created. |
| 2026-02-10 | Phase 1 | Riley completed Discovery phase. Research report delivered with: synthetic data for 51,340 members across 120 locations; 5 customer segments identified; churn funnel mapped (61% drop-off at "Free Drink Cliff"); 10 ranked root causes; competitive benchmarking vs 4 competitors; 10 actionable insights for Designer. Annualised revenue at risk: £8.6M. |
| 2026-02-10 | Phase 2 | Dana completed Solution Design. "NorthStar Rewards" programme designed with: 3-tier system (Explorer/Regular/Connoisseur); 4★/£1 earning rate; 7-level rewards catalogue (30–500 Stars); Welcome Week onboarding; streak tracker; weekly challenges; anti-churn triggers; personalisation engine; birthday rewards; mobile ordering (deferred to Month 2–3). 8 design goals with measurable targets. MoSCoW prioritisation: 10 Must / 5 Should / 5 Could / 4 Won't. Full traceability matrix to research. |
| 2026-02-10 | Phase 3 | Max completed Technical Build. Delivered 4 Python files (data_models, loyalty_engine, challenge_system, customer_simulation) + dashboard spec + implementation summary. All code runs on Python 3.10+ with zero dependencies. 90-day simulation results: +79% visits, +81% revenue, +943% reward engagement, retention doubled from 19% to 37%. |
| 2026-02-10 | Phase 4 | Casey completed Communications Package. 9 deliverables: 3-phase launch strategy (Tease/Launch/Sustain); messaging framework for all 5 segments; "The Comeback" re-engagement campaign (target: 7,113 reactivations); 56+ communication templates across email/push/SMS/in-app; in-store playbook; 90-day content calendar. |
| 2026-02-10 | Phase 5 | Morgan completed Manager Review. Quality: 9.0/10 overall. Coherence: Excellent — 10/10 across all phase transitions. 22 deliverables confirmed complete. 3 open risks flagged. 15 real-world implementation recommendations. Team retrospective completed. **PROJECT COMPLETE.** |
| 2026-02-10 | Phase 6 | PDF report generated: 18-page consolidated report via generate_report.py (fpdf2). Covers executive summary, all 5 phases, coherence analysis, risk register, 15 recommendations, team retrospective, and full deliverables appendix. Output: outputs/Team_AWESOME_Project_Report.pdf. |
| 2026-02-10 | Phase 7 | Web dashboard and GitHub Pages site delivered. Flask dashboard (dashboard.py) for local use with script execution, markdown rendering, and PDF download. Static site generator (build_site.py) produces self-contained docs/index.html (414 KB) with: all 22 deliverables rendered as HTML; pre-captured script outputs; interactive JavaScript simulation (port of customer_simulation.py); all 5 agent profiles; tabbed navigation for Phase 3 (6 tabs) and Phase 4 (9 tabs). PDF copied to docs/ for direct download. Ready for GitHub Pages deployment. |

---

*This document is maintained by Morgan the Manager and updated at each phase transition.*
*Final update: 2026-02-10 — All phases + post-project deliverables complete.*
