# QUICKSTART — Team AWESOME

## NorthSouth Coffee Loyalty Programme Recovery

---

## How This File Works

This file contains **checkpoint prompts** — ready-to-paste prompts that activate the next agent in the workflow. After each phase completes, a new prompt is added here so you (or anyone) can pick up the project exactly where it left off.

**To continue the project:** Copy the prompt under the current checkpoint and paste it into Claude Code.

---

## Project Status: `COMPLETE`

**All 5 phases + 2 post-project deliverables complete.**
**Phases completed:** 5 of 5 | **Post-project:** PDF Report + Web Dashboard/GitHub Pages

---

## Checkpoint 1 — Start Research Phase (Riley the Researcher)

**Status:** `COMPLETE` (2026-02-10)

**What was delivered:** Riley produced a comprehensive research report with synthetic data for 51,340 members across 120 locations. Key findings: 5 customer segments identified, 61% drop-off at the "Free Drink Cliff", 10 ranked root causes, competitive benchmarking vs 4 major chains, and £8.6M annualised revenue at risk. Report at `outputs/01_research_report.md`.

### Prompt:

```
We are continuing the Team AWESOME project for NorthSouth Coffee's loyalty
programme recovery. Read the project setup files to understand context:

- agents/01_researcher.md (Riley's persona and responsibilities)
- PROJECT_STATE.md (current project state)

Now activate Riley the Researcher (Agent 01). Your mission:

1. Generate realistic synthetic data for NorthSouth Coffee:
   - 120 locations, ~50,000 loyalty members, 6-month longitudinal data
   - App engagement metrics (DAU, WAU, session data)
   - Transaction data (frequency, basket size, redemptions)
   - Customer survey data (NPS, satisfaction, open feedback themes)

2. Analyse the data to produce:
   - Customer segmentation (at least 4 distinct segments)
   - Churn funnel analysis (sign-up → first visit → second visit → regular)
   - Root cause analysis for the 40% engagement drop
   - Competitive landscape comparison (at least 4 competitors)

3. Write findings to outputs/01_research_report.md

4. Update PROJECT_STATE.md:
   - Set Phase 1 status to COMPLETE
   - Fill in key metrics
   - Add any decisions to the decision log
   - Add entry to the changelog

5. Update QUICKSTART.md:
   - Mark this checkpoint as COMPLETE
   - Set Checkpoint 2 status to READY

Deliver a thorough, data-backed research report that gives Dana the Designer
everything she needs to create the solution.
```

---

## Checkpoint 2 — Start Design Phase (Dana the Designer)

**Status:** `COMPLETE` (2026-02-10)

**What was delivered:** Dana produced a comprehensive solution design for "NorthStar Rewards" — a complete programme overhaul with 3-tier system, 4★/£1 earning rate, 7-level rewards catalogue, Welcome Week onboarding, streaks, weekly challenges, anti-churn triggers, personalisation, birthday rewards, and mobile ordering. Every design decision traces to Riley's research. MoSCoW prioritisation with 10 Must-Haves for launch. Report at `outputs/02_solution_design.md`.

### Prompt:

```
We are continuing the Team AWESOME project for NorthSouth Coffee's loyalty
programme recovery. Read the context files:

- agents/02_designer.md (Dana's persona and responsibilities)
- outputs/01_research_report.md (Riley's research — your primary input)
- PROJECT_STATE.md (current project state)

Now activate Dana the Designer (Agent 02). Your mission:

1. Review Riley's research findings thoroughly
2. Design the revamped loyalty programme:
   - New programme structure (tiers, points, rewards, earning mechanics)
   - Customer journey map (to-be state with touchpoints and nudges)
   - App feature specifications
   - Gamification & retention mechanics (streaks, challenges, social, surprises)
   - Success metrics and KPI targets
   - Implementation priorities (MoSCoW)

3. Ensure every design decision traces back to a research finding

4. Write the solution design to outputs/02_solution_design.md

5. Update PROJECT_STATE.md:
   - Set Phase 2 status to COMPLETE
   - Add design decisions to the decision log
   - Add entry to the changelog

6. Update QUICKSTART.md:
   - Mark this checkpoint as COMPLETE
   - Set Checkpoint 3 status to READY

Design a programme that solves the "sign up and drop off" problem by making
ongoing engagement feel natural, rewarding, and fun.
```

---

## Checkpoint 3 — Start Build Phase (Max the Maker)

**Status:** `COMPLETE` (2026-02-10)

**What was delivered:** Max built 4 working Python files (data_models, loyalty_engine, challenge_system, customer_simulation) plus dashboard spec and implementation summary. All code runs on Python 3.10+ with zero dependencies. 90-day simulation shows: +79% visits, +81% revenue, +943% reward engagement, retention from 19% to 37%. Full loyalty engine with tiers, streaks, challenges, anti-churn, and birthday rewards. Code at `outputs/03_technical_build/`.

### Prompt:

```
We are continuing the Team AWESOME project for NorthSouth Coffee's loyalty
programme recovery. Read the context files:

- agents/03_maker.md (Max's persona and responsibilities)
- outputs/02_solution_design.md (Dana's design — your primary input)
- outputs/01_research_report.md (Riley's research — for context)
- PROJECT_STATE.md (current project state)

Now activate Max the Maker (Agent 03). Your mission:

1. Review Dana's solution design and Riley's research
2. Build the technical implementation:
   - outputs/03_technical_build/loyalty_engine.py — Points, tiers, rewards logic
   - outputs/03_technical_build/data_models.py — Database schema and models
   - outputs/03_technical_build/challenge_system.py — Gamification mechanics
   - outputs/03_technical_build/customer_simulation.py — 90-day journey simulation
   - outputs/03_technical_build/dashboard_spec.md — Analytics dashboard spec
   - outputs/03_technical_build/implementation_summary.md — Build overview

3. Ensure code runs and demonstrates the loyalty programme working
4. Run the simulation and include results showing improvement

5. Update PROJECT_STATE.md:
   - Set Phase 3 status to COMPLETE
   - Add technical decisions to the decision log
   - Add entry to the changelog

6. Update QUICKSTART.md:
   - Mark this checkpoint as COMPLETE
   - Set Checkpoint 4 status to READY

Build working, clean, documented code that brings Dana's design to life.
```

---

## Checkpoint 4 — Start Communications Phase (Casey the Communicator)

**Status:** `COMPLETE` (2026-02-10)

**What was delivered:** Casey produced a comprehensive communications package: 3-phase launch strategy (Tease/Launch/Sustain); messaging framework for all 5 segments with objection handling; "The Comeback" re-engagement campaign targeting 32,350 lapsed members (goal: 7,113 reactivations); 8 email templates, 25+ push templates, 12 in-app messages, 11 SMS templates; in-store playbook with barista scripts and signage guide; 90-day content calendar with 60+ touchpoints plus automated triggers. Files at `outputs/04_communications/`.

### Prompt:

```
We are continuing the Team AWESOME project for NorthSouth Coffee's loyalty
programme recovery. Read the context files:

- agents/04_communications.md (Casey's persona and responsibilities)
- outputs/03_technical_build/implementation_summary.md (Max's build overview)
- outputs/02_solution_design.md (Dana's design)
- outputs/01_research_report.md (Riley's research — for customer segments)
- PROJECT_STATE.md (current project state)

Now activate Casey the Communicator (Agent 04). Your mission:

1. Review the build, design, and research outputs
2. Create the communications package:
   - outputs/04_communications/launch_strategy.md — Phased go-to-market plan
   - outputs/04_communications/messaging_framework.md — Core messages by segment
   - outputs/04_communications/re_engagement_campaign.md — Win-back campaign
   - outputs/04_communications/templates/email_templates.md — Launch & engagement emails
   - outputs/04_communications/templates/push_notifications.md — Trigger-based pushes
   - outputs/04_communications/templates/in_app_messages.md — Contextual in-app copy
   - outputs/04_communications/templates/sms_templates.md — Key moment SMS
   - outputs/04_communications/in_store_playbook.md — Barista scripts & signage
   - outputs/04_communications/content_calendar.md — 90-day comms plan

3. Use NorthSouth Coffee's brand voice (warm, energetic, personal, playful)
4. Ensure all messaging aligns with actual programme features from the build

5. Update PROJECT_STATE.md:
   - Set Phase 4 status to COMPLETE
   - Add entry to the changelog

6. Update QUICKSTART.md:
   - Mark this checkpoint as COMPLETE
   - Set Checkpoint 5 status to READY

Create communications that make customers excited to re-engage with the
revamped loyalty programme.
```

---

## Checkpoint 5 — Start Manager Review (Morgan the Manager)

**Status:** `COMPLETE` (2026-02-10)

**What was delivered:** Morgan reviewed all 22 deliverables across 5 phases. Quality scored 9.0/10 overall. Coherence rated Excellent — every design decision traces to research, every build matches the design, every communication accurately represents the build. 3 open risks flagged (reward economics, reactivation targets, tier reset policy). 15 real-world implementation recommendations provided. Team retrospective completed with 6 strengths and 5 improvement areas. Final report at `outputs/05_manager_report.md`.

### Prompt:

```
We are continuing the Team AWESOME project for NorthSouth Coffee's loyalty
programme recovery. Read ALL project files:

- agents/05_manager.md (Morgan's persona and responsibilities)
- outputs/01_research_report.md (Riley's research)
- outputs/02_solution_design.md (Dana's design)
- outputs/03_technical_build/ (Max's build — all files)
- outputs/04_communications/ (Casey's comms — all files)
- PROJECT_STATE.md (current project state)

Now activate Morgan the Manager (Agent 05). Your mission:

1. Review ALL team outputs against the quality checklist in your persona
2. Conduct a coherence check:
   - Do design decisions trace back to research findings?
   - Does the build implement the design faithfully?
   - Do communications accurately represent what was built?
   - Is there a consistent story from problem to solution?

3. Produce the final manager's report:
   - outputs/05_manager_report.md including:
     - Executive summary of the entire project
     - Phase-by-phase quality assessment
     - Coherence analysis
     - Risk register (final state)
     - Recommendations for real-world implementation
     - Team retrospective (what went well, what to improve)

4. Finalise PROJECT_STATE.md:
   - Set Phase 5 and overall status to COMPLETE
   - Fill in all remaining fields
   - Final changelog entry

5. Finalise QUICKSTART.md:
   - Mark this checkpoint as COMPLETE
   - Record project completion

Present a final executive summary to the user highlighting the key outcomes
and next steps for NorthSouth Coffee.
```

---

## Checkpoint 6 — PDF Report Generation

**Status:** `COMPLETE` (2026-02-10)

**What was delivered:** Morgan generated an 18-page consolidated PDF report using fpdf2 via `generate_report.py`. The report covers: cover page, table of contents, executive summary, all 5 phases with data tables, quality scorecard (9.0/10), coherence analysis, risk register, 15 implementation recommendations, team retrospective, and full deliverables appendix. Output at `outputs/Team_AWESOME_Project_Report.pdf`.

### Prompt:

```
Have the manager create a full project report for the user in pdf format.

This will:
1. Read generate_report.py (already written)
2. Run: python -X utf8 generate_report.py
3. Verify output at outputs/Team_AWESOME_Project_Report.pdf
```

---

## Checkpoint 7 — Web Dashboard & GitHub Pages Deployment

**Status:** `COMPLETE` (2026-02-10)

**What was delivered:** Two presentation layers built for the project:

**Local Dashboard** (`dashboard.py`): Flask web app at localhost:5000 with sidebar navigation, markdown rendering, script execution from browser, PDF download. Requires `pip install flask markdown`.

**Static Site for GitHub Pages** (`build_site.py` → `docs/index.html`): Self-contained 414 KB HTML file with all 22 deliverables embedded, pre-captured script outputs, interactive JavaScript simulation (port of customer_simulation.py with adjustable parameters), all 5 agent profiles, tabbed navigation. Zero dependencies for visitors — works in any browser.

### Prompt:

```
Create a UI for the user to access the built python reports and solutions
in this project. Then create a static HTML solution to push into GitHub
and make accessible to anyone with the link.

This will:
1. Install flask and markdown: pip install flask markdown
2. Create dashboard.py (Flask app for local use)
3. Create build_site.py (static site generator)
4. Run: python -X utf8 build_site.py
5. Output: docs/index.html + docs/Team_AWESOME_Project_Report.pdf
6. For GitHub Pages: push to repo, enable Pages on docs/ folder
```

---

## Checkpoint 8 — Push to GitHub (READY)

**Status:** `READY`

**What to do:** Initialise a git repo, push to GitHub, and enable GitHub Pages.

### Prompt:

```
Initialise a git repository for the Team AWESOME project. Create a
.gitignore for Python. Commit all project files. Then help me push to
GitHub and enable GitHub Pages on the docs/ folder.
```

---

## Completion Record

| Checkpoint | Agent | Status | Date Completed |
|-----------|-------|--------|----------------|
| 1 — Research | Riley | `COMPLETE` | 2026-02-10 |
| 2 — Design | Dana | `COMPLETE` | 2026-02-10 |
| 3 — Build | Max | `COMPLETE` | 2026-02-10 |
| 4 — Communications | Casey | `COMPLETE` | 2026-02-10 |
| 5 — Manager Review | Morgan | `COMPLETE` | 2026-02-10 |
| 6 — PDF Report | Morgan | `COMPLETE` | 2026-02-10 |
| 7 — Web Dashboard & GitHub Pages | Morgan | `COMPLETE` | 2026-02-10 |
| 8 — Push to GitHub | — | `READY` | — |

**Project completed:** Yes (2026-02-10)
**Post-project deliverables:** Complete (2026-02-10)

---

*This file is updated at each checkpoint by the completing agent.*
