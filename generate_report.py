"""
Team AWESOME — Full Project Report PDF Generator
Morgan the Manager | NorthSouth Coffee Loyalty Programme Recovery

Generates a comprehensive PDF report consolidating all 5 phases.
"""

from fpdf import FPDF
from datetime import date


class ProjectReport(FPDF):
    """Custom PDF class for Team AWESOME project report."""

    def __init__(self):
        super().__init__()
        self.set_auto_page_break(auto=True, margin=20)

    def header(self):
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(130, 130, 130)
        if self.page_no() > 1:
            self.cell(0, 6, "Team AWESOME | NorthSouth Coffee Loyalty Programme Recovery", align="L")
            self.cell(0, 6, f"Page {self.page_no()}", align="R", new_x="LMARGIN", new_y="NEXT")
            self.line(10, 14, 200, 14)
            self.ln(4)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 7)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, "Confidential | Generated 2026-02-10 | Team AWESOME", align="C")

    def cover_page(self):
        self.add_page()
        self.ln(40)
        # Title
        self.set_font("Helvetica", "B", 32)
        self.set_text_color(40, 60, 80)
        self.cell(0, 15, "NorthSouth Coffee", align="C", new_x="LMARGIN", new_y="NEXT")
        self.set_font("Helvetica", "B", 28)
        self.set_text_color(180, 100, 30)
        self.cell(0, 15, "Loyalty Programme Recovery", align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(8)
        self.set_font("Helvetica", "", 16)
        self.set_text_color(80, 80, 80)
        self.cell(0, 10, "Full Project Report", align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(15)
        # Divider
        self.set_draw_color(180, 100, 30)
        self.set_line_width(1)
        self.line(60, self.get_y(), 150, self.get_y())
        self.ln(15)
        # Team
        self.set_font("Helvetica", "B", 14)
        self.set_text_color(40, 60, 80)
        self.cell(0, 10, "Team AWESOME", align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(5)
        self.set_font("Helvetica", "", 11)
        self.set_text_color(80, 80, 80)
        agents = [
            "Riley the Researcher  |  Dana the Designer  |  Max the Maker",
            "Casey the Communicator  |  Morgan the Manager",
        ]
        for line in agents:
            self.cell(0, 7, line, align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(20)
        self.set_font("Helvetica", "", 10)
        self.cell(0, 7, "Date: 10 February 2026", align="C", new_x="LMARGIN", new_y="NEXT")
        self.cell(0, 7, "Status: COMPLETE", align="C", new_x="LMARGIN", new_y="NEXT")
        self.cell(0, 7, "Quality Rating: 9.0/10 | Coherence: Excellent", align="C", new_x="LMARGIN", new_y="NEXT")

    def section_title(self, title, level=1):
        if level == 1:
            self.ln(6)
            self.set_font("Helvetica", "B", 18)
            self.set_text_color(40, 60, 80)
            self.cell(0, 12, title, new_x="LMARGIN", new_y="NEXT")
            self.set_draw_color(180, 100, 30)
            self.set_line_width(0.6)
            self.line(10, self.get_y(), 200, self.get_y())
            self.ln(4)
        elif level == 2:
            self.ln(4)
            self.set_font("Helvetica", "B", 14)
            self.set_text_color(60, 80, 100)
            self.cell(0, 10, title, new_x="LMARGIN", new_y="NEXT")
            self.ln(1)
        elif level == 3:
            self.ln(3)
            self.set_font("Helvetica", "B", 11)
            self.set_text_color(80, 80, 80)
            self.cell(0, 8, title, new_x="LMARGIN", new_y="NEXT")
            self.ln(1)

    def body_text(self, text):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(50, 50, 50)
        self.multi_cell(0, 5.5, text)
        self.ln(2)

    def bold_text(self, text):
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(50, 50, 50)
        self.multi_cell(0, 5.5, text)
        self.ln(1)

    def bullet(self, text, indent=15):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(50, 50, 50)
        self.set_x(self.l_margin)
        self.cell(indent, 5.5, " -")
        w = self.w - self.r_margin - self.get_x()
        self.multi_cell(w, 5.5, text)
        self.set_x(self.l_margin)

    def key_value(self, key, value):
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(60, 60, 60)
        self.cell(70, 6, key)
        self.set_font("Helvetica", "", 10)
        self.set_text_color(50, 50, 50)
        self.cell(0, 6, str(value), new_x="LMARGIN", new_y="NEXT")

    def table(self, headers, rows, col_widths=None):
        if col_widths is None:
            col_widths = [190 / len(headers)] * len(headers)
        # Header
        self.set_font("Helvetica", "B", 9)
        self.set_fill_color(40, 60, 80)
        self.set_text_color(255, 255, 255)
        for i, header in enumerate(headers):
            self.cell(col_widths[i], 7, header, border=1, fill=True, align="C")
        self.ln()
        # Rows
        self.set_font("Helvetica", "", 9)
        self.set_text_color(50, 50, 50)
        fill = False
        for row in rows:
            if self.get_y() > 265:
                self.add_page()
                self.set_font("Helvetica", "B", 9)
                self.set_fill_color(40, 60, 80)
                self.set_text_color(255, 255, 255)
                for i, header in enumerate(headers):
                    self.cell(col_widths[i], 7, header, border=1, fill=True, align="C")
                self.ln()
                self.set_font("Helvetica", "", 9)
                self.set_text_color(50, 50, 50)
                fill = False
            if fill:
                self.set_fill_color(245, 245, 245)
            else:
                self.set_fill_color(255, 255, 255)
            for i, cell_val in enumerate(row):
                align = "L" if i == 0 else "C"
                self.cell(col_widths[i], 6, str(cell_val), border=1, fill=True, align=align)
            self.ln()
            fill = not fill
        self.ln(3)

    def highlight_box(self, text, color="blue"):
        if color == "blue":
            self.set_fill_color(230, 240, 250)
            self.set_draw_color(40, 60, 80)
        elif color == "green":
            self.set_fill_color(230, 250, 235)
            self.set_draw_color(40, 120, 60)
        elif color == "orange":
            self.set_fill_color(255, 243, 224)
            self.set_draw_color(180, 100, 30)
        self.set_line_width(0.4)
        self.set_font("Helvetica", "", 10)
        self.set_text_color(50, 50, 50)
        x = self.get_x()
        y = self.get_y()
        self.multi_cell(190, 6, text, border=1, fill=True)
        self.ln(3)


def build_report():
    pdf = ProjectReport()

    # ===================== COVER PAGE =====================
    pdf.cover_page()

    # ===================== TABLE OF CONTENTS =====================
    pdf.add_page()
    pdf.section_title("Table of Contents")
    toc = [
        "1.  Executive Summary",
        "2.  Project Overview",
        "3.  Phase 1: Research (Riley the Researcher)",
        "4.  Phase 2: Solution Design (Dana the Designer)",
        "5.  Phase 3: Technical Build (Max the Maker)",
        "6.  Phase 4: Communications (Casey the Communicator)",
        "7.  Phase 5: Manager Review (Morgan the Manager)",
        "8.  Coherence Analysis",
        "9.  Risk Register",
        "10. Implementation Recommendations",
        "11. Team Retrospective",
        "12. Appendix: Full Deliverables List",
    ]
    for item in toc:
        pdf.set_font("Helvetica", "", 11)
        pdf.set_text_color(50, 50, 50)
        pdf.cell(0, 8, item, new_x="LMARGIN", new_y="NEXT")

    # ===================== 1. EXECUTIVE SUMMARY =====================
    pdf.add_page()
    pdf.section_title("1. Executive Summary")

    pdf.body_text(
        "NorthSouth Coffee, a chain with 120 locations, experienced a 40% decline in loyalty programme "
        "engagement over six months. Customers were signing up for a free drink and never returning. "
        "Team AWESOME was assembled to diagnose the problem and deliver a complete solution."
    )

    pdf.body_text(
        "The team identified the root cause as the 'Free Drink Cliff' -- a 61% drop-off between "
        "the sign-up bonus and second purchase, driven by an empty incentive gap of 7 weeks, zero "
        "onboarding communications, and an uncompetitive reward structure."
    )

    pdf.body_text(
        "The solution, 'NorthStar Rewards', is a complete programme overhaul featuring a 3-tier system, "
        "4x faster earning rate, Welcome Week onboarding, streaks, weekly challenges, and anti-churn "
        "triggers. Working prototypes were built, a 90-day simulation proved the concept, and a "
        "comprehensive go-to-market package was created."
    )

    pdf.section_title("Key Outcomes", level=2)
    pdf.table(
        ["Metric", "Before", "After (12-month target)", "Change"],
        [
            ["Active loyalty members", "25,200 (49%)", "42,000 (75%)", "+67%"],
            ["Monthly loyalty revenue", "GBP 793,800", "GBP 1,350,000", "+70%"],
            ["Day-7 return rate", "35.9%", "65%", "+29pp"],
            ["NPS score", "-3", "+25", "+28 points"],
            ["Annual revenue recovery", "--", "GBP 6.6M", "of GBP 8.6M at risk"],
        ],
        col_widths=[50, 40, 50, 50],
    )

    pdf.highlight_box(
        "RECOMMENDATION: This project is complete and ready for stakeholder presentation. "
        "With the noted production considerations, NorthStar Rewards can move to implementation planning.",
        color="green",
    )

    # ===================== 2. PROJECT OVERVIEW =====================
    pdf.add_page()
    pdf.section_title("2. Project Overview")

    pdf.section_title("The Problem", level=2)
    pdf.body_text(
        "NorthSouth Coffee's 'BeanPoints' loyalty programme had 51,340 registered members but only "
        "25,200 (49%) were active -- down from 42,000 (96%) just six months earlier. The programme "
        "was a revolving door: customers signed up for a free drink and left. GBP 8.6M in annual "
        "revenue was at risk."
    )

    pdf.section_title("The Team", level=2)
    pdf.table(
        ["Agent", "Role", "Phase", "Motto"],
        [
            ["Riley", "Researcher", "1 - Discovery", "You can't fix what you don't understand"],
            ["Dana", "Designer", "2 - Solution", "Great design makes the right thing easy"],
            ["Max", "Maker", "3 - Build", "Ship it. Then make it better."],
            ["Casey", "Communicator", "4 - Launch", "If they don't know, it doesn't exist"],
            ["Morgan", "Manager", "5 - Review", "A team that communicates, delivers"],
        ],
        col_widths=[25, 35, 35, 95],
    )

    pdf.section_title("Sequential Workflow", level=2)
    pdf.body_text(
        "Team AWESOME operates as a sequential pipeline: each agent's output becomes the next "
        "agent's input. Riley researches, Dana designs based on research, Max builds based on design, "
        "Casey communicates based on the build, and Morgan reviews everything for quality and coherence."
    )

    pdf.highlight_box(
        "WORKFLOW: Research --> Design --> Build --> Communicate --> Review\n"
        "Each phase produces documented deliverables. Every decision is traceable to the prior phase.",
        color="blue",
    )

    # ===================== 3. PHASE 1: RESEARCH =====================
    pdf.add_page()
    pdf.section_title("3. Phase 1: Research (Riley the Researcher)")

    pdf.section_title("Mission", level=2)
    pdf.body_text(
        "Generate synthetic data for NorthSouth Coffee's loyalty programme, analyse customer behaviour, "
        "identify root causes for the 40% engagement drop, and produce actionable findings for the Designer."
    )

    pdf.section_title("Synthetic Data Generated", level=2)
    pdf.table(
        ["Dataset", "Records", "Period"],
        [
            ["Member Profiles", "51,340", "18 months"],
            ["Transaction Log", "~1.2M", "6 months"],
            ["App Events", "~3.8M", "6 months"],
            ["Reward Redemptions", "87,420", "6 months"],
            ["Customer Survey", "2,150", "Dec 2025"],
            ["Store Manager Interviews", "24", "Jan 2026"],
        ],
        col_widths=[70, 50, 70],
    )

    pdf.section_title("Customer Segments", level=2)
    pdf.table(
        ["Segment", "Size", "% Members", "Visits/Mo", "Revenue", "Trend"],
        [
            ["Ghost Members", "19,500", "38%", "0", "0%", "Growing rapidly"],
            ["One-and-Done", "12,850", "25%", "0.3", "4%", "Growing"],
            ["Drifters", "9,250", "18%", "1.8", "16%", "Declining"],
            ["Steady Sippers", "7,200", "14%", "5.2", "37%", "Stable"],
            ["Power Brewers", "2,540", "5%", "12.4", "43%", "Stable"],
        ],
        col_widths=[35, 22, 25, 25, 25, 58],
    )

    pdf.section_title("The Free Drink Cliff", level=2)
    pdf.highlight_box(
        "CRITICAL FINDING: Between redeeming the sign-up bonus and making a 2nd purchase, "
        "61% of members vanish. This is the single biggest point of failure in the loyalty programme.\n\n"
        "Cause: After the free drink, the next reward is 50 points (GBP 50 spend) away. "
        "Zero communications are sent in the first 7 days. There is no 'quick win' available.",
        color="orange",
    )

    pdf.section_title("Root Causes (Top 5)", level=2)
    pdf.table(
        ["Rank", "Root Cause", "Impact"],
        [
            ["1", "Empty middle: no incentive between sign-up and reward", "10/10"],
            ["2", "No early engagement journey / onboarding", "9/10"],
            ["3", "Uncompetitive reward structure (7-week wait)", "8/10"],
            ["4", "No personalisation or relevance", "7/10"],
            ["5", "Missing hygiene features (mobile order, birthday)", "7/10"],
        ],
        col_widths=[20, 130, 40],
    )

    pdf.section_title("Competitive Gaps", level=2)
    pdf.body_text(
        "NorthSouth Coffee is the only major chain without a tier system, has the slowest time-to-reward "
        "(7 weeks vs 2-3 weeks for competitors), no gamification, no mobile ordering, no personalisation, "
        "and no birthday reward. The programme trails Starbucks, Costa, Pret, and Dunkin' on every dimension."
    )

    pdf.section_title("Financial Impact", level=2)
    pdf.table(
        ["Metric", "Value"],
        [
            ["Monthly revenue decline from loyalty churn", "GBP 718,200"],
            ["Annualised revenue at risk", "GBP 8,618,400"],
            ["Revenue per active loyalty member/month", "GBP 31.50"],
            ["Revenue per non-loyalty customer/month", "GBP 18.70"],
            ["Loyalty member premium", "68% more spend"],
            ["Retention ROI", "17.5x"],
        ],
        col_widths=[110, 80],
    )

    pdf.bold_text("Quality Rating: 9.0/10")

    # ===================== 4. PHASE 2: DESIGN =====================
    pdf.add_page()
    pdf.section_title("4. Phase 2: Solution Design (Dana the Designer)")

    pdf.section_title("Mission", level=2)
    pdf.body_text(
        "Transform Riley's research findings into a concrete, actionable solution design for the "
        "revamped loyalty programme. Every design decision must trace back to a research finding."
    )

    pdf.section_title("Programme Rebrand", level=2)
    pdf.highlight_box(
        "OLD: BeanPoints -- generic, transactional\n"
        "NEW: NorthStar Rewards -- 'Every sip gets you closer.'\n\n"
        "Rationale: Plays on brand name (NorthSouth), evokes aspiration and direction, "
        "positions the programme as a journey rather than a transaction.",
        color="blue",
    )

    pdf.section_title("New Points Economy", level=2)
    pdf.table(
        ["Parameter", "Old (BeanPoints)", "New (NorthStar)", "Impact"],
        [
            ["Earning rate", "1 pt / GBP 1", "4 Stars / GBP 1", "4x faster"],
            ["First reward", "50 pts (GBP 50)", "30 Stars (GBP 7.50)", "~2 visits"],
            ["Reward variety", "1 item", "7 levels (30-500 Stars)", "Full catalogue"],
            ["Effective reward rate", "2.0%", "6.5%", "Competitive"],
        ],
        col_widths=[42, 42, 48, 48],
    )

    pdf.section_title("3-Tier System", level=2)
    pdf.table(
        ["Tier", "Requirement", "Earning", "Key Perks"],
        [
            ["Explorer", "All members", "4 Stars/GBP", "Standard rewards, birthday drink"],
            ["Regular", "150+ Stars/qtr", "5 Stars/GBP", "Free upgrades, streak saver"],
            ["Connoisseur", "400+ Stars/qtr", "6 Stars/GBP", "Weekly surprises, early access"],
        ],
        col_widths=[35, 40, 35, 80],
    )

    pdf.section_title("Welcome Week: Bridging the Cliff", level=2)
    pdf.body_text(
        "The centrepiece innovation: a structured 7-day onboarding with 3 escalating challenges "
        "that earn 75 bonus Stars. This directly bridges the Free Drink Cliff by giving new members "
        "an immediate next goal after their sign-up drink."
    )
    pdf.table(
        ["Challenge", "Action", "Bonus Stars"],
        [
            ["1. Welcome Back", "Return within 48 hours", "+15 Stars"],
            ["2. Taste Explorer", "Try a food item", "+20 Stars"],
            ["3. Three's the Charm", "Make your 3rd visit", "+40 Stars"],
            ["TOTAL", "", "+75 Stars"],
        ],
        col_widths=[55, 75, 60],
    )

    pdf.section_title("Gamification Mechanics", level=2)
    pdf.table(
        ["Mechanic", "Psychological Principle", "Implementation"],
        [
            ["Streaks", "Loss aversion", "Daily visits, milestones at 3/7/14/30 days"],
            ["Weekly Challenges", "Variable reinforcement", "6 rotating types, tier-scaled"],
            ["Surprise Rewards", "Variable reward schedule", "Random monthly bonuses"],
            ["Tier Progress", "Endowed progress effect", "Visual progress bar to next tier"],
            ["Birthday Reward", "Reciprocity", "Free drink + double Stars all week"],
        ],
        col_widths=[40, 50, 100],
    )

    pdf.section_title("Success Targets", level=2)
    pdf.table(
        ["KPI", "Current", "6-Month Target", "12-Month Target"],
        [
            ["Active members", "25,200 (49%)", "35,000 (65%)", "42,000 (75%)"],
            ["Day-7 return rate", "35.9%", "55%", "65%"],
            ["Avg visits/member/month", "3.1", "5.0", "6.5"],
            ["NPS", "-3", "+15", "+25"],
            ["Monthly loyalty revenue", "GBP 793,800", "GBP 1,100,000", "GBP 1,350,000"],
        ],
        col_widths=[48, 38, 42, 42],
    )

    pdf.section_title("Implementation Priorities (MoSCoW)", level=2)
    pdf.table(
        ["Priority", "Count", "Examples"],
        [
            ["Must Have (Launch)", "10", "Points economy, Welcome Week, tiers, streaks, birthday"],
            ["Should Have (Mo 2-3)", "5", "Mobile ordering, personalisation, referrals"],
            ["Could Have (Mo 4-6)", "5", "Surprise rewards, seasonal challenges, stats"],
            ["Won't Have (v1)", "4", "Badges, social feed, subscription, AI chatbot"],
        ],
        col_widths=[50, 20, 120],
    )

    pdf.bold_text("Quality Rating: 9.5/10")

    # ===================== 5. PHASE 3: BUILD =====================
    pdf.add_page()
    pdf.section_title("5. Phase 3: Technical Build (Max the Maker)")

    pdf.section_title("Mission", level=2)
    pdf.body_text(
        "Build working Python prototypes of the loyalty engine, data models, challenge system, "
        "and customer simulation. All code must run and demonstrate the programme functioning."
    )

    pdf.section_title("Deliverables", level=2)
    pdf.table(
        ["File", "Purpose", "Lines", "Status"],
        [
            ["data_models.py", "Schema, data classes, tier/reward config", "~280", "Working"],
            ["loyalty_engine.py", "Stars, tiers, rewards, streaks, anti-churn", "~310", "Working"],
            ["challenge_system.py", "Welcome Week, challenges, scoring", "~330", "Working"],
            ["customer_simulation.py", "90-day cohort comparison", "~400", "Working"],
            ["dashboard_spec.md", "9-dashboard analytics specification", "~280", "Complete"],
            ["implementation_summary.md", "Build documentation", "~200", "Complete"],
        ],
        col_widths=[48, 72, 25, 25],
    )

    pdf.section_title("Key Technical Features Implemented", level=2)
    pdf.body_text(
        "The prototype implements all Must-Have features from Dana's design with zero drift: "
        "points economy (4/5/6 Stars per GBP by tier), 3-tier system with automatic evaluation, "
        "7-reward catalogue, Welcome Week with 3 progressive challenges (75 bonus Stars), "
        "streak tracking with 4 milestones, weekly challenges (6 types, tier-scaled), "
        "anti-churn trigger detection (4 thresholds), birthday rewards, and engagement scoring."
    )

    pdf.section_title("90-Day Simulation Results", level=2)
    pdf.highlight_box(
        "SIMULATION: 200-customer cohort over 90 days, old BeanPoints vs new NorthStar Rewards\n\n"
        "Total Visits:     +79%  (1,624 --> 2,909)\n"
        "Total Revenue:    +81%  (GBP 9,908 --> GBP 17,900)\n"
        "Rewards Redeemed: +943% (134 --> 1,398)\n"
        "Overall Retention: 19% --> 37% (+18 percentage points)",
        color="green",
    )

    pdf.section_title("Results by Segment", level=2)
    pdf.table(
        ["Segment", "Visits/Week Old", "Visits/Week New", "Change", "Key Improvement"],
        [
            ["Ghost Members", "0.2", "0.8", "+300%", "Dramatic engagement increase"],
            ["One-and-Done", "0.5", "1.3", "+160%", "Programme now 'worth it'"],
            ["Drifters", "1.0", "1.7", "+70%", "Retention: 0% to 100%"],
            ["Steady Sippers", "1.8", "2.3", "+28%", "Steady uplift"],
            ["Power Brewers", "3.9", "4.5", "+15%", "Rewards: 56 to 319"],
        ],
        col_widths=[35, 33, 33, 24, 65],
    )

    pdf.section_title("Projected Full-Scale Impact", level=2)
    pdf.table(
        ["Metric", "Old Programme", "New Programme"],
        [
            ["Monthly active members", "25,200", "~41,000"],
            ["Monthly revenue (loyalty)", "GBP 793,800", "~GBP 1,350,000"],
            ["Annual revenue uplift", "--", "~GBP 6,670,000"],
        ],
        col_widths=[55, 60, 60],
    )

    pdf.bold_text("Quality Rating: 8.5/10")

    # ===================== 6. PHASE 4: COMMUNICATIONS =====================
    pdf.add_page()
    pdf.section_title("6. Phase 4: Communications (Casey the Communicator)")

    pdf.section_title("Mission", level=2)
    pdf.body_text(
        "Create a comprehensive go-to-market communications package to launch NorthStar Rewards, "
        "win back lapsed members, and sustain engagement. Every message must accurately represent "
        "programme features and use the NorthSouth Coffee brand voice."
    )

    pdf.section_title("Deliverables", level=2)
    pdf.table(
        ["Deliverable", "Contents"],
        [
            ["Launch Strategy", "3-phase rollout (Tease/Launch/Sustain), launch day playbook"],
            ["Messaging Framework", "Brand voice, 8 taglines, 6 segment value propositions"],
            ["Re-engagement Campaign", "'The Comeback' -- 4-week win-back for 32,350 lapsed members"],
            ["Email Templates", "8 ready-to-deploy emails with merge fields"],
            ["Push Notifications", "25+ trigger-based push templates across 7 categories"],
            ["In-App Messages", "12 contextual in-app messages"],
            ["SMS Templates", "11 SMS templates (all GDPR-compliant)"],
            ["In-Store Playbook", "Barista scripts, signage guide, manager checklists"],
            ["Content Calendar", "90-day day-by-day plan with 60+ touchpoints"],
        ],
        col_widths=[50, 140],
    )

    pdf.section_title("3-Phase Launch Strategy", level=2)
    pdf.table(
        ["Phase", "Period", "Goal", "Key Actions"],
        [
            ["TEASE", "T-14 to T-1", "Build anticipation", "Mystery posters, countdown, teasers"],
            ["LAUNCH", "T-Day to T+14", "Maximum impact", "Full rollout, win-back campaign starts"],
            ["SUSTAIN", "T+15 to T+90", "Embed habits", "Weekly challenges, monthly summaries"],
        ],
        col_widths=[30, 35, 45, 80],
    )

    pdf.section_title("'The Comeback' Re-engagement Campaign", level=2)
    pdf.highlight_box(
        "TARGET: 32,350 lapsed members (19,500 Ghost + 12,850 One-and-Done)\n"
        "OFFER: 50 bonus Stars credited to accounts (= instant free pastry)\n"
        "DURATION: 30-day escalating sequence across email, SMS, push\n"
        "GOAL: Reactivate 7,113 members (22% overall)\n"
        "PROJECTED MONTHLY REVENUE: GBP 128,000/month from reactivated members",
        color="orange",
    )

    pdf.section_title("Brand Voice", level=2)
    pdf.body_text(
        "All communications use the NorthSouth Coffee voice: Warm (like your favourite barista), "
        "Energetic (upbeat without being pushy), Personal (knows your name and order), "
        "Playful (coffee puns welcome), and Inclusive (everyone belongs). "
        "Core rule: write like a friendly barista, not a corporation."
    )

    pdf.section_title("In-Store Transformation", level=2)
    pdf.body_text(
        "The in-store playbook shifts baristas from sign-up pushers to engagement partners. "
        "Includes: 5 talking point scripts for different customer moments, signage guide for all "
        "120 locations (6 placement types), store manager checklists for pre-launch/launch/ongoing, "
        "FAQ for 8 common questions, and barista incentive programme tied to engagement quality."
    )

    pdf.bold_text("Quality Rating: 9.0/10")

    # ===================== 7. PHASE 5: MANAGER REVIEW =====================
    pdf.add_page()
    pdf.section_title("7. Phase 5: Manager Review (Morgan the Manager)")

    pdf.section_title("Quality Scorecard", level=2)
    pdf.table(
        ["Phase", "Agent", "Rating", "Completeness", "Coherence"],
        [
            ["1 - Research", "Riley", "9.0/10", "100%", "N/A (first)"],
            ["2 - Design", "Dana", "9.5/10", "100%", "10/10"],
            ["3 - Build", "Max", "8.5/10", "100%", "10/10"],
            ["4 - Communications", "Casey", "9.0/10", "100%", "10/10"],
            ["OVERALL", "Team AWESOME", "9.0/10", "100%", "Excellent"],
        ],
        col_widths=[40, 35, 30, 40, 35],
    )

    pdf.section_title("Phase Strengths", level=2)
    pdf.bullet("Riley: Churn funnel is immediately compelling; financial case is strong")
    pdf.bullet("Dana: Welcome Week is the standout innovation; full traceability matrix")
    pdf.bullet("Max: Zero external dependencies; probabilistic simulation is credible")
    pdf.bullet("Casey: 'The Comeback' campaign is strategically excellent; brand voice is consistent")

    pdf.section_title("Areas for Improvement", level=2)
    pdf.bullet("Simulation doesn't model combined programme + comms effect")
    pdf.bullet("No unit tests on prototype code")
    pdf.bullet("Templates don't address accessibility or multi-language support")
    pdf.bullet("Tier demotion policy could frustrate members at quarter boundaries")

    # ===================== 8. COHERENCE ANALYSIS =====================
    pdf.add_page()
    pdf.section_title("8. Coherence Analysis")

    pdf.body_text(
        "The critical question: does the thread from research to launch tell one consistent story? "
        "Morgan reviewed every phase transition for logical consistency."
    )

    pdf.section_title("Research to Design", level=2)
    pdf.body_text(
        "10 out of 10 research findings are directly addressed in the design. Every design decision "
        "includes a citation to the specific research section it addresses. Dana's traceability "
        "matrix (Solution Design, Section 11) provides complete coverage."
    )

    pdf.section_title("Design to Build", level=2)
    pdf.body_text(
        "Every design specification is implemented in working code with zero drift. Tier thresholds, "
        "reward costs, streak milestones, challenge types, and earning rates all match exactly. "
        "Max added an engagement scoring system (0-100) that wasn't in the design but adds "
        "operational value without contradicting it."
    )

    pdf.section_title("Build to Communications", level=2)
    pdf.body_text(
        "Every feature mentioned in communications templates actually exists in the build. "
        "No over-promising. Mobile ordering is correctly positioned as 'coming soon' rather than "
        "available at launch. Star costs, tier names, and reward descriptions are consistent."
    )

    pdf.highlight_box(
        "COHERENCE VERDICT: EXCELLENT\n\n"
        "Research (10/10) --> Design (10/10) --> Build (10/10) --> Communications (10/10)\n\n"
        "The project tells a single, consistent story from diagnosis to launch. "
        "Every claim is supported. Every feature is real. Every message is honest.",
        color="green",
    )

    # ===================== 9. RISK REGISTER =====================
    pdf.section_title("9. Risk Register (Final State)")
    pdf.table(
        ["#", "Risk", "Status", "Assessment"],
        [
            ["1", "Synthetic data may not reflect reality", "Mitigated", "Based on published benchmarks"],
            ["2", "Over-engineering for hypothetical", "Mitigated", "MoSCoW keeps scope practical"],
            ["3", "Comms promise non-existent features", "Closed", "Coherence check: zero issues"],
            ["4", "Reward generosity erodes margins", "Open", "6.5% rate needs CFO modelling"],
            ["5", "Reactivation targets optimistic", "Open", "Needs comms + mechanics combined"],
            ["6", "Tier resets frustrate members", "Open", "Consider grace period policy"],
            ["7", "Windows encoding in sim code", "Resolved", "Fixed with UTF-8 flag"],
            ["8", "No unit tests in prototype", "Accepted", "Appropriate for academic scope"],
        ],
        col_widths=[10, 75, 30, 75],
    )

    # ===================== 10. RECOMMENDATIONS =====================
    pdf.add_page()
    pdf.section_title("10. Implementation Recommendations")

    pdf.section_title("Immediate (Pre-Launch)", level=2)
    pdf.bullet("Run reward economics through detailed P&L model -- 6.5% rate needs CFO sign-off")
    pdf.bullet("Define BeanPoints-to-Stars migration formula -- communicate generously")
    pdf.bullet("Commission app development (React Native/Flutter) with UI/UX design")
    pdf.bullet("Deploy database schema; set up push, email, and SMS infrastructure")
    pdf.bullet("Schedule 2-week barista training using in-store playbook")
    pdf.bullet("Set up A/B testing framework for campaign optimisation from Day 1")

    pdf.section_title("Launch Month", level=2)
    pdf.bullet("Pilot at 10 stores for 2 weeks before full 120-location rollout")
    pdf.bullet("Monitor Day-7 return rate hourly in launch week -- this is the #1 metric")
    pdf.bullet("Prepare customer support scripts for BeanPoints migration questions")
    pdf.bullet("Set up social listening for sentiment monitoring")

    pdf.section_title("Post-Launch (Month 2-6)", level=2)
    pdf.bullet("Launch mobile ordering at Month 3")
    pdf.bullet("Deploy ML-based personalisation engine using accumulated purchase data")
    pdf.bullet("Evaluate tier demotion policy -- consider grace period or 'protect your tier' challenge")
    pdf.bullet("At Month 3: assess breakage rate and reward cost vs revenue uplift")
    pdf.bullet("Hire dedicated Loyalty Programme Manager, Data Analyst, and CRM Specialist")

    # ===================== 11. RETROSPECTIVE =====================
    pdf.section_title("11. Team Retrospective")

    pdf.section_title("What Went Well", level=2)
    pdf.bullet("Sequential handoff model created natural quality gates between phases")
    pdf.bullet("Traceability from research to design to build to comms is unbreakable")
    pdf.bullet("Zero drift between design specification and code implementation")
    pdf.bullet("Communications accurately represent the build -- no over-promising")
    pdf.bullet("Data-driven approach gave every decision a quantitative foundation")
    pdf.bullet("MoSCoW prioritisation prevented feature creep")

    pdf.section_title("What Could Improve", level=2)
    pdf.bullet("Combined simulation modelling both programme mechanics AND comms effects")
    pdf.bullet("User input loops between phases for stakeholder review gates")
    pdf.bullet("Unit test coverage on prototype code")
    pdf.bullet("Accessibility and multi-language considerations in communications")
    pdf.bullet("Tighter mapping between dashboard spec and Dana's specific KPI targets")

    pdf.section_title("Key Lessons Learned", level=2)
    pdf.body_text(
        "1. Start with the churn funnel -- mapping the full journey reveals the cliff instantly.\n"
        "2. The empty middle kills programmes -- ensure a reward within 2-3 visits.\n"
        "3. Behavioural science beats feature lists -- psychology drives better design.\n"
        "4. Communications are not an afterthought -- Build and Comms are co-equal partners.\n"
        "5. Coherence is a team sport -- each phase must explicitly reference its predecessor."
    )

    # ===================== 12. APPENDIX =====================
    pdf.add_page()
    pdf.section_title("12. Appendix: Full Deliverables List")

    pdf.body_text("22 deliverables produced across 5 phases:")

    pdf.section_title("Project Setup (7 files)", level=3)
    pdf.table(
        ["File", "Description"],
        [
            ["agents/01_researcher.md", "Riley's persona and responsibilities"],
            ["agents/02_designer.md", "Dana's persona and responsibilities"],
            ["agents/03_maker.md", "Max's persona and responsibilities"],
            ["agents/04_communications.md", "Casey's persona and responsibilities"],
            ["agents/05_manager.md", "Morgan's persona and responsibilities"],
            ["PROJECT_STATE.md", "Project planning and progress tracker"],
            ["QUICKSTART.md", "Checkpoint prompts for project continuation"],
        ],
        col_widths=[75, 115],
    )

    pdf.section_title("Phase Outputs (15 files)", level=3)
    pdf.table(
        ["Phase", "File", "Description"],
        [
            ["1", "outputs/01_research_report.md", "Research report with synthetic data"],
            ["2", "outputs/02_solution_design.md", "NorthStar Rewards design"],
            ["3", "outputs/03_technical_build/data_models.py", "Database schema and models"],
            ["3", "outputs/03_technical_build/loyalty_engine.py", "Core programme logic"],
            ["3", "outputs/03_technical_build/challenge_system.py", "Gamification mechanics"],
            ["3", "outputs/03_technical_build/customer_simulation.py", "90-day simulation"],
            ["3", "outputs/03_technical_build/dashboard_spec.md", "Analytics dashboard spec"],
            ["3", "outputs/03_technical_build/implementation_summary.md", "Build documentation"],
            ["4", "outputs/04_communications/launch_strategy.md", "Go-to-market plan"],
            ["4", "outputs/04_communications/messaging_framework.md", "Messages by segment"],
            ["4", "outputs/04_communications/re_engagement_campaign.md", "The Comeback campaign"],
            ["4", "outputs/04_communications/templates/ (4 files)", "Email, push, in-app, SMS"],
            ["4", "outputs/04_communications/in_store_playbook.md", "Barista scripts and signage"],
            ["4", "outputs/04_communications/content_calendar.md", "90-day comms plan"],
            ["5", "outputs/05_manager_report.md", "Final manager's report"],
        ],
        col_widths=[15, 85, 90],
    )

    # Final page
    pdf.ln(10)
    pdf.set_draw_color(180, 100, 30)
    pdf.set_line_width(1)
    pdf.line(60, pdf.get_y(), 150, pdf.get_y())
    pdf.ln(8)
    pdf.set_font("Helvetica", "B", 14)
    pdf.set_text_color(40, 60, 80)
    pdf.cell(0, 10, "Project Status: COMPLETE", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 11)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(0, 8, "Team AWESOME | NorthSouth Coffee Loyalty Programme Recovery", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, "10 February 2026", align="C", new_x="LMARGIN", new_y="NEXT")

    return pdf


if __name__ == "__main__":
    import os
    pdf = build_report()
    output_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(output_dir, "outputs", "Team_AWESOME_Project_Report.pdf")
    pdf.output(output_path)
    print(f"PDF report generated: {output_path}")
    print(f"Pages: {pdf.page_no()}")
