"""
build_site.py — Static Site Generator for Team AWESOME
========================================================
Reads all project files, runs Python scripts, and generates
a self-contained docs/index.html for GitHub Pages.

Usage:
    python build_site.py
"""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import markdown

# ---------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
OUTPUTS_DIR = BASE_DIR / "outputs"
AGENTS_DIR = BASE_DIR / "agents"
DOCS_DIR = BASE_DIR / "docs"
TECH_DIR = OUTPUTS_DIR / "03_technical_build"
COMMS_DIR = OUTPUTS_DIR / "04_communications"

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def md_to_html(filepath):
    """Convert a markdown file to HTML."""
    text = Path(filepath).read_text(encoding="utf-8")
    return markdown.markdown(text, extensions=["tables", "fenced_code", "toc", "nl2br"])


def read_text(filepath):
    """Read a file as text."""
    return Path(filepath).read_text(encoding="utf-8")


def run_script(path, cwd=None):
    """Run a Python script and return stdout."""
    try:
        r = subprocess.run(
            [sys.executable, "-X", "utf8", str(path)],
            capture_output=True, text=True, timeout=120,
            cwd=str(cwd or Path(path).parent),
            encoding="utf-8", errors="replace",
        )
        return r.stdout if r.returncode == 0 else f"[Error]\n{r.stderr}"
    except Exception as e:
        return f"[Error] {e}"


# ---------------------------------------------------------------------------
# Build
# ---------------------------------------------------------------------------

def main():
    print("Building static site...")
    DOCS_DIR.mkdir(exist_ok=True)

    # ---- 1. Read markdown files ----
    print("  Reading markdown files...")
    md_files = {
        "research":        OUTPUTS_DIR / "01_research_report.md",
        "design":          OUTPUTS_DIR / "02_solution_design.md",
        "dashboard_spec":  TECH_DIR / "dashboard_spec.md",
        "impl_summary":    TECH_DIR / "implementation_summary.md",
        "launch":          COMMS_DIR / "launch_strategy.md",
        "messaging":       COMMS_DIR / "messaging_framework.md",
        "reengage":        COMMS_DIR / "re_engagement_campaign.md",
        "email_tpl":       COMMS_DIR / "templates" / "email_templates.md",
        "push_tpl":        COMMS_DIR / "templates" / "push_notifications.md",
        "inapp_tpl":       COMMS_DIR / "templates" / "in_app_messages.md",
        "sms_tpl":         COMMS_DIR / "templates" / "sms_templates.md",
        "instore":         COMMS_DIR / "in_store_playbook.md",
        "calendar":        COMMS_DIR / "content_calendar.md",
        "manager":         OUTPUTS_DIR / "05_manager_report.md",
        "state":           BASE_DIR / "PROJECT_STATE.md",
        "quickstart":      BASE_DIR / "QUICKSTART.md",
    }
    pages = {}
    for key, path in md_files.items():
        if path.exists():
            pages[key] = md_to_html(path)
        else:
            pages[key] = f"<p>File not found: {path.name}</p>"

    # ---- 2. Read agent profiles ----
    print("  Reading agent profiles...")
    agent_files = [
        ("Riley the Researcher", "01_researcher.md"),
        ("Dana the Designer",    "02_designer.md"),
        ("Max the Maker",        "03_maker.md"),
        ("Casey the Communicator","04_communications.md"),
        ("Morgan the Manager",   "05_manager.md"),
    ]
    agents_html = []
    for name, fname in agent_files:
        p = AGENTS_DIR / fname
        agents_html.append({"name": name, "html": md_to_html(p) if p.exists() else ""})

    # ---- 3. Read Python source files ----
    print("  Reading Python source...")
    py_files = {
        "data_models":    TECH_DIR / "data_models.py",
        "loyalty_engine": TECH_DIR / "loyalty_engine.py",
        "challenge_sys":  TECH_DIR / "challenge_system.py",
        "simulation":     TECH_DIR / "customer_simulation.py",
    }
    py_source = {}
    for key, path in py_files.items():
        py_source[key] = read_text(path) if path.exists() else ""

    # ---- 4. Run scripts ----
    print("  Running Python scripts (this may take a moment)...")
    script_outputs = {}
    scripts = [
        ("data_models",    TECH_DIR / "data_models.py"),
        ("loyalty_engine", TECH_DIR / "loyalty_engine.py"),
        ("challenge_sys",  TECH_DIR / "challenge_system.py"),
        ("simulation",     TECH_DIR / "customer_simulation.py"),
    ]
    for key, path in scripts:
        print(f"    Running {path.name}...")
        script_outputs[key] = run_script(path)

    # ---- 5. Copy PDF if exists ----
    pdf_src = OUTPUTS_DIR / "Team_AWESOME_Project_Report.pdf"
    if pdf_src.exists():
        shutil.copy2(pdf_src, DOCS_DIR / "Team_AWESOME_Project_Report.pdf")
        print("  Copied PDF to docs/")

    # ---- 6. Build the data payload ----
    data = {
        "pages": pages,
        "agents": agents_html,
        "pySource": py_source,
        "scriptOutputs": script_outputs,
    }
    data_json = json.dumps(data, ensure_ascii=False)

    # ---- 7. Generate HTML ----
    print("  Generating index.html...")
    html = build_html(data_json)
    (DOCS_DIR / "index.html").write_text(html, encoding="utf-8")

    size_kb = len(html.encode("utf-8")) / 1024
    print(f"\n  Done! docs/index.html ({size_kb:.0f} KB)")
    print(f"  Open: file:///{DOCS_DIR / 'index.html'}")


# ---------------------------------------------------------------------------
# HTML Generation
# ---------------------------------------------------------------------------

def build_html(data_json):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>NorthStar Rewards | Team AWESOME</title>
<style>
{CSS}
</style>
</head>
<body>

<!-- Sidebar -->
<aside class="sidebar" id="sidebar">
  <div class="sidebar-brand">
    <h1>NorthStar Rewards</h1>
    <div class="subtitle">Team AWESOME</div>
  </div>
  <nav>
    <div class="nav-section">Overview</div>
    <a href="#home" data-page="home" class="nav-link active">
      <span class="nav-icon">&#11088;</span> Dashboard</a>
    <a href="#pdf" data-page="pdf" class="nav-link">
      <span class="nav-icon">&#128214;</span> PDF Report</a>

    <div class="nav-section">Phases</div>
    <a href="#phase-1" data-page="phase-1" class="nav-link">
      <span class="dot" style="background:#2563eb"></span> 1 &mdash; Research</a>
    <a href="#phase-2" data-page="phase-2" class="nav-link">
      <span class="dot" style="background:#7c3aed"></span> 2 &mdash; Design</a>
    <a href="#phase-3" data-page="phase-3" class="nav-link">
      <span class="dot" style="background:#059669"></span> 3 &mdash; Build</a>
    <a href="#phase-4" data-page="phase-4" class="nav-link">
      <span class="dot" style="background:#d97706"></span> 4 &mdash; Communications</a>
    <a href="#phase-5" data-page="phase-5" class="nav-link">
      <span class="dot" style="background:#dc2626"></span> 5 &mdash; Manager Review</a>

    <div class="nav-section">Interactive</div>
    <a href="#simulation" data-page="simulation" class="nav-link">
      <span class="nav-icon">&#9654;</span> Run Simulation</a>
    <a href="#scripts" data-page="scripts" class="nav-link">
      <span class="nav-icon">&#128187;</span> Script Outputs</a>

    <div class="nav-section">Reference</div>
    <a href="#agents" data-page="agents" class="nav-link">
      <span class="nav-icon">&#128101;</span> Agent Profiles</a>
    <a href="#state" data-page="state" class="nav-link">
      <span class="nav-icon">&#128203;</span> Project State</a>
  </nav>
</aside>

<!-- Mobile header -->
<div class="mobile-header" id="mobileHeader">
  <button class="hamburger" onclick="toggleSidebar()">&#9776;</button>
  <span>NorthStar Rewards &mdash; Team AWESOME</span>
</div>

<!-- Main -->
<main class="main" id="main">

  <!-- HOME -->
  <section class="page" id="page-home">
    <div class="page-header">
      <h1>Project Dashboard</h1>
      <p class="subtitle-text">NorthSouth Coffee Loyalty Programme Recovery &mdash; All 5 phases complete</p>
    </div>
    <div class="stats-row">
      <div class="stat-card"><div class="stat-value">9.0</div><div class="stat-label">Quality /10</div></div>
      <div class="stat-card"><div class="stat-value">22</div><div class="stat-label">Deliverables</div></div>
      <div class="stat-card"><div class="stat-value">5/5</div><div class="stat-label">Phases</div></div>
      <div class="stat-card"><div class="stat-value">+79%</div><div class="stat-label">Visits</div></div>
      <div class="stat-card"><div class="stat-value">+81%</div><div class="stat-label">Revenue</div></div>
    </div>

    <h2 class="section-heading">Workflow Phases</h2>
    <div class="card-grid">
      <a href="#phase-1" class="card phase-card" onclick="navigate('phase-1')">
        <div class="phase-stripe" style="background:#2563eb"></div>
        <div class="phase-head"><div class="phase-num" style="background:#2563eb">1</div>
        <div><h3>Research</h3><span class="agent-label">Riley the Researcher</span></div></div>
        <p class="phase-body">Synthetic data for 51,340 members. 5 segments identified. 61% "Free Drink Cliff" drop-off. 10 root causes. GBP 8.6M at risk.</p>
        <span class="badge-complete">COMPLETE</span>
      </a>
      <a href="#phase-2" class="card phase-card" onclick="navigate('phase-2')">
        <div class="phase-stripe" style="background:#7c3aed"></div>
        <div class="phase-head"><div class="phase-num" style="background:#7c3aed">2</div>
        <div><h3>Solution Design</h3><span class="agent-label">Dana the Designer</span></div></div>
        <p class="phase-body">NorthStar Rewards: 3-tier system, 4 Stars/GBP 1, 7-level rewards, Welcome Week, gamification, MoSCoW priorities.</p>
        <span class="badge-complete">COMPLETE</span>
      </a>
      <a href="#phase-3" class="card phase-card" onclick="navigate('phase-3')">
        <div class="phase-stripe" style="background:#059669"></div>
        <div class="phase-head"><div class="phase-num" style="background:#059669">3</div>
        <div><h3>Technical Build</h3><span class="agent-label">Max the Maker</span></div></div>
        <p class="phase-body">4 Python modules. 90-day simulation: +79% visits, +81% revenue, +943% reward engagement, retention 19% to 37%.</p>
        <span class="badge-complete">COMPLETE</span>
      </a>
      <a href="#phase-4" class="card phase-card" onclick="navigate('phase-4')">
        <div class="phase-stripe" style="background:#d97706"></div>
        <div class="phase-head"><div class="phase-num" style="background:#d97706">4</div>
        <div><h3>Communications</h3><span class="agent-label">Casey the Communicator</span></div></div>
        <p class="phase-body">3-phase launch. "The Comeback" campaign for 32,350 lapsed members. 56+ templates. 90-day content calendar.</p>
        <span class="badge-complete">COMPLETE</span>
      </a>
      <a href="#phase-5" class="card phase-card" onclick="navigate('phase-5')">
        <div class="phase-stripe" style="background:#dc2626"></div>
        <div class="phase-head"><div class="phase-num" style="background:#dc2626">5</div>
        <div><h3>Manager Review</h3><span class="agent-label">Morgan the Manager</span></div></div>
        <p class="phase-body">Quality 9.0/10. Coherence: Excellent. 3 open risks. 15 implementation recommendations. Full retrospective.</p>
        <span class="badge-complete">COMPLETE</span>
      </a>
    </div>

    <h2 class="section-heading">Quick Actions</h2>
    <div class="quick-actions">
      <a href="#pdf" class="btn btn-accent" onclick="navigate('pdf')">Download PDF Report</a>
      <a href="#simulation" class="btn btn-green" onclick="navigate('simulation')">Run Simulation</a>
      <a href="#scripts" class="btn btn-secondary" onclick="navigate('scripts')">Script Outputs</a>
    </div>
  </section>

  <!-- PDF -->
  <section class="page hidden" id="page-pdf">
    <div class="page-header">
      <div class="breadcrumb"><a href="#home" onclick="navigate('home')">Dashboard</a> / PDF Report</div>
      <h1>Project Report (PDF)</h1>
    </div>
    <div class="card" style="text-align:center; padding:48px;">
      <div style="font-size:64px; margin-bottom:16px;">&#128214;</div>
      <h2 style="margin-bottom:8px;">Team AWESOME Project Report</h2>
      <p class="subtitle-text" style="margin-bottom:24px;">Full consolidated report &mdash; 18 pages covering all 5 phases</p>
      <a href="Team_AWESOME_Project_Report.pdf" download class="btn btn-accent" style="font-size:16px; padding:12px 32px;">Download PDF</a>
      <p class="subtitle-text" style="margin-top:12px; font-size:12px;">If the link does not work, the PDF is in the project&#39;s <code>outputs/</code> folder.</p>
    </div>
  </section>

  <!-- PHASE 1 -->
  <section class="page hidden" id="page-phase-1">
    <div class="page-header">
      <div class="breadcrumb"><a href="#home" onclick="navigate('home')">Dashboard</a> / Phase 1</div>
      <h1><span class="phase-num-inline" style="background:#2563eb">1</span> Research</h1>
      <p class="subtitle-text">Riley the Researcher &mdash; Discovery &amp; As-Is Analysis</p>
    </div>
    <div class="doc-container"><div class="doc-toolbar"><span class="doc-path">outputs/01_research_report.md</span></div>
    <div class="doc-content" id="content-research"></div></div>
  </section>

  <!-- PHASE 2 -->
  <section class="page hidden" id="page-phase-2">
    <div class="page-header">
      <div class="breadcrumb"><a href="#home" onclick="navigate('home')">Dashboard</a> / Phase 2</div>
      <h1><span class="phase-num-inline" style="background:#7c3aed">2</span> Solution Design</h1>
      <p class="subtitle-text">Dana the Designer &mdash; To-Be Programme Blueprint</p>
    </div>
    <div class="doc-container"><div class="doc-toolbar"><span class="doc-path">outputs/02_solution_design.md</span></div>
    <div class="doc-content" id="content-design"></div></div>
  </section>

  <!-- PHASE 3 -->
  <section class="page hidden" id="page-phase-3">
    <div class="page-header">
      <div class="breadcrumb"><a href="#home" onclick="navigate('home')">Dashboard</a> / Phase 3</div>
      <h1><span class="phase-num-inline" style="background:#059669">3</span> Technical Build</h1>
      <p class="subtitle-text">Max the Maker &mdash; Working Prototype Code</p>
    </div>
    <div class="tabs" id="tabs-p3">
      <button class="tab active" onclick="switchSubTab('p3','impl_summary')">Summary</button>
      <button class="tab" onclick="switchSubTab('p3','dashboard_spec')">Dashboard Spec</button>
      <button class="tab" onclick="switchSubTab('p3','src-data_models')">data_models.py</button>
      <button class="tab" onclick="switchSubTab('p3','src-loyalty_engine')">loyalty_engine.py</button>
      <button class="tab" onclick="switchSubTab('p3','src-challenge_sys')">challenge_system.py</button>
      <button class="tab" onclick="switchSubTab('p3','src-simulation')">simulation.py</button>
    </div>
    <div class="doc-container">
      <div class="doc-content subtab-panel" id="p3-impl_summary"></div>
      <div class="doc-content subtab-panel hidden" id="p3-dashboard_spec"></div>
      <div class="doc-content subtab-panel hidden" id="p3-src-data_models"></div>
      <div class="doc-content subtab-panel hidden" id="p3-src-loyalty_engine"></div>
      <div class="doc-content subtab-panel hidden" id="p3-src-challenge_sys"></div>
      <div class="doc-content subtab-panel hidden" id="p3-src-simulation"></div>
    </div>
  </section>

  <!-- PHASE 4 -->
  <section class="page hidden" id="page-phase-4">
    <div class="page-header">
      <div class="breadcrumb"><a href="#home" onclick="navigate('home')">Dashboard</a> / Phase 4</div>
      <h1><span class="phase-num-inline" style="background:#d97706">4</span> Communications</h1>
      <p class="subtitle-text">Casey the Communicator &mdash; Launch Strategy &amp; Campaigns</p>
    </div>
    <div class="tabs" id="tabs-p4">
      <button class="tab active" onclick="switchSubTab('p4','launch')">Launch Strategy</button>
      <button class="tab" onclick="switchSubTab('p4','messaging')">Messaging</button>
      <button class="tab" onclick="switchSubTab('p4','reengage')">Re-engagement</button>
      <button class="tab" onclick="switchSubTab('p4','email_tpl')">Email</button>
      <button class="tab" onclick="switchSubTab('p4','push_tpl')">Push</button>
      <button class="tab" onclick="switchSubTab('p4','inapp_tpl')">In-App</button>
      <button class="tab" onclick="switchSubTab('p4','sms_tpl')">SMS</button>
      <button class="tab" onclick="switchSubTab('p4','instore')">In-Store</button>
      <button class="tab" onclick="switchSubTab('p4','calendar')">Calendar</button>
    </div>
    <div class="doc-container">
      <div class="doc-content subtab-panel" id="p4-launch"></div>
      <div class="doc-content subtab-panel hidden" id="p4-messaging"></div>
      <div class="doc-content subtab-panel hidden" id="p4-reengage"></div>
      <div class="doc-content subtab-panel hidden" id="p4-email_tpl"></div>
      <div class="doc-content subtab-panel hidden" id="p4-push_tpl"></div>
      <div class="doc-content subtab-panel hidden" id="p4-inapp_tpl"></div>
      <div class="doc-content subtab-panel hidden" id="p4-sms_tpl"></div>
      <div class="doc-content subtab-panel hidden" id="p4-instore"></div>
      <div class="doc-content subtab-panel hidden" id="p4-calendar"></div>
    </div>
  </section>

  <!-- PHASE 5 -->
  <section class="page hidden" id="page-phase-5">
    <div class="page-header">
      <div class="breadcrumb"><a href="#home" onclick="navigate('home')">Dashboard</a> / Phase 5</div>
      <h1><span class="phase-num-inline" style="background:#dc2626">5</span> Manager Review</h1>
      <p class="subtitle-text">Morgan the Manager &mdash; Quality Assurance &amp; Final Report</p>
    </div>
    <div class="doc-container"><div class="doc-toolbar"><span class="doc-path">outputs/05_manager_report.md</span></div>
    <div class="doc-content" id="content-manager"></div></div>
  </section>

  <!-- SIMULATION -->
  <section class="page hidden" id="page-simulation">
    <div class="page-header">
      <div class="breadcrumb"><a href="#home" onclick="navigate('home')">Dashboard</a> / Simulation</div>
      <h1>Interactive Customer Simulation</h1>
      <p class="subtitle-text">JavaScript port of the 90-day cohort simulation &mdash; runs entirely in your browser</p>
    </div>

    <div class="card">
      <h3 style="margin-bottom:16px;">Simulation Parameters</h3>
      <div class="sim-controls">
        <div class="control-group">
          <label>Customers per cohort</label>
          <input type="range" id="simCustomers" min="50" max="500" step="50" value="200">
          <span id="simCustomersVal">200</span>
        </div>
        <div class="control-group">
          <label>Simulation days</label>
          <input type="range" id="simDays" min="30" max="180" step="30" value="90">
          <span id="simDaysVal">90</span>
        </div>
        <div class="control-group">
          <label>Random seed</label>
          <input type="number" id="simSeed" value="42" min="1" max="99999" style="width:80px;">
        </div>
        <button class="btn btn-green" onclick="runSimulation()" id="simRunBtn">Run Simulation</button>
      </div>
    </div>

    <div id="simResults" class="hidden">
      <h2 class="section-heading">Results</h2>
      <div class="stats-row" id="simStats"></div>

      <h3 style="margin:20px 0 12px;">Segment Breakdown</h3>
      <div class="card" style="overflow-x:auto; padding:0;">
        <table class="sim-table" id="simTable">
          <thead></thead><tbody></tbody>
        </table>
      </div>

      <h3 style="margin:20px 0 12px;">Visual Comparison</h3>
      <div class="card" id="simChart"></div>

      <h3 style="margin:20px 0 12px;">Sample Journeys</h3>
      <div id="simJourneys"></div>
    </div>
  </section>

  <!-- SCRIPT OUTPUTS -->
  <section class="page hidden" id="page-scripts">
    <div class="page-header">
      <div class="breadcrumb"><a href="#home" onclick="navigate('home')">Dashboard</a> / Script Outputs</div>
      <h1>Pre-captured Script Outputs</h1>
      <p class="subtitle-text">Output from running each Python module</p>
    </div>
    <div class="tabs" id="tabs-scripts">
      <button class="tab active" onclick="switchSubTab('scripts','out-simulation')">Simulation</button>
      <button class="tab" onclick="switchSubTab('scripts','out-loyalty_engine')">Loyalty Engine</button>
      <button class="tab" onclick="switchSubTab('scripts','out-challenge_sys')">Challenge System</button>
      <button class="tab" onclick="switchSubTab('scripts','out-data_models')">Data Models</button>
    </div>
    <div class="terminal-container">
      <div class="subtab-panel" id="scripts-out-simulation"><pre class="terminal" id="term-simulation"></pre></div>
      <div class="subtab-panel hidden" id="scripts-out-loyalty_engine"><pre class="terminal" id="term-loyalty_engine"></pre></div>
      <div class="subtab-panel hidden" id="scripts-out-challenge_sys"><pre class="terminal" id="term-challenge_sys"></pre></div>
      <div class="subtab-panel hidden" id="scripts-out-data_models"><pre class="terminal" id="term-data_models"></pre></div>
    </div>
  </section>

  <!-- AGENTS -->
  <section class="page hidden" id="page-agents">
    <div class="page-header">
      <div class="breadcrumb"><a href="#home" onclick="navigate('home')">Dashboard</a> / Agents</div>
      <h1>Agent Profiles</h1>
      <p class="subtitle-text">The 5 agents of Team AWESOME</p>
    </div>
    <div class="tabs" id="tabs-agents">
      <button class="tab active" onclick="switchSubTab('agents','agent-0')">Riley</button>
      <button class="tab" onclick="switchSubTab('agents','agent-1')">Dana</button>
      <button class="tab" onclick="switchSubTab('agents','agent-2')">Max</button>
      <button class="tab" onclick="switchSubTab('agents','agent-3')">Casey</button>
      <button class="tab" onclick="switchSubTab('agents','agent-4')">Morgan</button>
    </div>
    <div class="doc-container">
      <div class="doc-content subtab-panel" id="agents-agent-0"></div>
      <div class="doc-content subtab-panel hidden" id="agents-agent-1"></div>
      <div class="doc-content subtab-panel hidden" id="agents-agent-2"></div>
      <div class="doc-content subtab-panel hidden" id="agents-agent-3"></div>
      <div class="doc-content subtab-panel hidden" id="agents-agent-4"></div>
    </div>
  </section>

  <!-- PROJECT STATE -->
  <section class="page hidden" id="page-state">
    <div class="page-header">
      <div class="breadcrumb"><a href="#home" onclick="navigate('home')">Dashboard</a> / Project State</div>
      <h1>Project State</h1>
    </div>
    <div class="tabs" id="tabs-state">
      <button class="tab active" onclick="switchSubTab('state','state-md')">PROJECT_STATE.md</button>
      <button class="tab" onclick="switchSubTab('state','quick-md')">QUICKSTART.md</button>
    </div>
    <div class="doc-container">
      <div class="doc-content subtab-panel" id="state-state-md"></div>
      <div class="doc-content subtab-panel hidden" id="state-quick-md"></div>
    </div>
  </section>

  <div class="footer">
    NorthSouth Coffee Loyalty Programme Recovery &mdash; Team AWESOME &mdash; CE Masters, AI Agent Teams
  </div>
</main>

<div class="overlay hidden" id="overlay" onclick="toggleSidebar()"></div>

<script>
// === DATA (injected at build time) ===
const DATA = {data_json};

// === INITIALISE CONTENT ===
function initContent() {{
  const p = DATA.pages;
  // Phase content
  setHTML("content-research", p.research);
  setHTML("content-design", p.design);
  setHTML("content-manager", p.manager);

  // Phase 3 sub-tabs
  setHTML("p3-impl_summary", p.impl_summary);
  setHTML("p3-dashboard_spec", p.dashboard_spec);
  setHTML("p3-src-data_models", "<pre><code>" + esc(DATA.pySource.data_models) + "</code></pre>");
  setHTML("p3-src-loyalty_engine", "<pre><code>" + esc(DATA.pySource.loyalty_engine) + "</code></pre>");
  setHTML("p3-src-challenge_sys", "<pre><code>" + esc(DATA.pySource.challenge_sys) + "</code></pre>");
  setHTML("p3-src-simulation", "<pre><code>" + esc(DATA.pySource.simulation) + "</code></pre>");

  // Phase 4 sub-tabs
  setHTML("p4-launch", p.launch);
  setHTML("p4-messaging", p.messaging);
  setHTML("p4-reengage", p.reengage);
  setHTML("p4-email_tpl", p.email_tpl);
  setHTML("p4-push_tpl", p.push_tpl);
  setHTML("p4-inapp_tpl", p.inapp_tpl);
  setHTML("p4-sms_tpl", p.sms_tpl);
  setHTML("p4-instore", p.instore);
  setHTML("p4-calendar", p.calendar);

  // Script outputs
  const s = DATA.scriptOutputs;
  setText("term-simulation", s.simulation);
  setText("term-loyalty_engine", s.loyalty_engine);
  setText("term-challenge_sys", s.challenge_sys);
  setText("term-data_models", s.data_models);

  // Agents
  DATA.agents.forEach((a, i) => setHTML("agents-agent-" + i, a.html));

  // State
  setHTML("state-state-md", p.state);
  setHTML("state-quick-md", p.quickstart);
}}

function setHTML(id, html) {{ const el = document.getElementById(id); if (el) el.innerHTML = html; }}
function setText(id, text) {{ const el = document.getElementById(id); if (el) el.textContent = text; }}
function esc(s) {{ const d = document.createElement("div"); d.textContent = s; return d.innerHTML; }}

// === NAVIGATION ===
function navigate(page) {{
  document.querySelectorAll(".page").forEach(p => p.classList.add("hidden"));
  const target = document.getElementById("page-" + page);
  if (target) target.classList.remove("hidden");

  document.querySelectorAll(".nav-link").forEach(a => a.classList.remove("active"));
  const link = document.querySelector('[data-page="' + page + '"]');
  if (link) link.classList.add("active");

  window.scrollTo(0, 0);
  if (window.innerWidth < 900) closeSidebar();
}}

function handleHash() {{
  const hash = location.hash.replace("#", "") || "home";
  navigate(hash);
}}

window.addEventListener("hashchange", handleHash);

// === SUB-TABS ===
function switchSubTab(group, key) {{
  const container = document.getElementById("tabs-" + group);
  if (!container) return;
  container.querySelectorAll(".tab").forEach(t => t.classList.remove("active"));
  event.target.classList.add("active");

  document.querySelectorAll('[id^="' + group + '-"]').forEach(p => {{
    if (p.classList.contains("subtab-panel")) p.classList.add("hidden");
  }});
  const panel = document.getElementById(group + "-" + key);
  if (panel) panel.classList.remove("hidden");
}}

// === MOBILE SIDEBAR ===
function toggleSidebar() {{
  document.getElementById("sidebar").classList.toggle("open");
  document.getElementById("overlay").classList.toggle("hidden");
}}
function closeSidebar() {{
  document.getElementById("sidebar").classList.remove("open");
  document.getElementById("overlay").classList.add("hidden");
}}

// === SIMULATION CONTROLS ===
document.addEventListener("DOMContentLoaded", function() {{
  const cSlider = document.getElementById("simCustomers");
  const dSlider = document.getElementById("simDays");
  if (cSlider) cSlider.oninput = () => document.getElementById("simCustomersVal").textContent = cSlider.value;
  if (dSlider) dSlider.oninput = () => document.getElementById("simDaysVal").textContent = dSlider.value;
}});

// === JAVASCRIPT SIMULATION ENGINE ===
// (Port of customer_simulation.py)

function seededRandom(seed) {{
  // Simple mulberry32 PRNG
  return function() {{
    seed |= 0; seed = seed + 0x6D2B79F5 | 0;
    let t = Math.imul(seed ^ seed >>> 15, 1 | seed);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  }};
}}

const SEGMENTS = [
  {{ name: "Ghost Member", pct: 0.38,
    old: {{ visitProb: 0.03, churnDay: 7, basket: 4.20, foodRate: 0.10, wwComplete: 0.0, visitBoost: 1.0, churnDelay: 0 }},
    new_: {{ visitProb: 0.12, churnDay: 21, basket: 4.50, foodRate: 0.20, wwComplete: 0.35, visitBoost: 2.0, churnDelay: 14 }}
  }},
  {{ name: "One-and-Done", pct: 0.25,
    old: {{ visitProb: 0.08, churnDay: 21, basket: 5.00, foodRate: 0.15, wwComplete: 0.0, visitBoost: 1.0, churnDelay: 0 }},
    new_: {{ visitProb: 0.18, churnDay: 45, basket: 5.40, foodRate: 0.30, wwComplete: 0.55, visitBoost: 2.2, churnDelay: 24 }}
  }},
  {{ name: "Drifter", pct: 0.18,
    old: {{ visitProb: 0.15, churnDay: 60, basket: 5.40, foodRate: 0.25, wwComplete: 0.0, visitBoost: 1.0, churnDelay: 0 }},
    new_: {{ visitProb: 0.22, churnDay: 0, basket: 5.80, foodRate: 0.35, wwComplete: 0.70, visitBoost: 1.5, churnDelay: 0 }}
  }},
  {{ name: "Steady Sipper", pct: 0.14,
    old: {{ visitProb: 0.25, churnDay: 0, basket: 5.80, foodRate: 0.35, wwComplete: 0.0, visitBoost: 1.0, churnDelay: 0 }},
    new_: {{ visitProb: 0.30, churnDay: 0, basket: 6.00, foodRate: 0.40, wwComplete: 0.80, visitBoost: 1.2, churnDelay: 0 }}
  }},
  {{ name: "Power Brewer", pct: 0.05,
    old: {{ visitProb: 0.55, churnDay: 0, basket: 6.50, foodRate: 0.45, wwComplete: 0.0, visitBoost: 1.0, churnDelay: 0 }},
    new_: {{ visitProb: 0.60, churnDay: 0, basket: 7.00, foodRate: 0.50, wwComplete: 0.95, visitBoost: 1.1, churnDelay: 0 }}
  }}
];

const STREAK_MILESTONES = {{3: 10, 7: 30, 14: 75, 30: 150}};

function simulateJourney(profile, days, programme, rand) {{
  const isNew = programme === "new";
  const starsPerPound = isNew ? 4 : 1;
  const rewardCost = isNew ? 30 : 50;
  const p = isNew ? profile.new_ : profile.old;

  let visits = 0, spend = 0, stars = 0, rewards = 0, streak = 0, longestStreak = 0;
  let churned = false, churnDay = 0, lastVisitDay = -999;
  const wwDone = isNew && rand() < p.wwComplete;
  let wwVisits = 0;

  const effectiveChurnDay = isNew ? p.churnDay + p.churnDelay : p.churnDay;

  for (let day = 0; day < days; day++) {{
    if (churned) break;
    if (effectiveChurnDay > 0 && day >= effectiveChurnDay) {{
      const churnProb = Math.min(0.95, (day - effectiveChurnDay) / 30);
      if (rand() < churnProb) {{ churned = true; churnDay = day; break; }}
    }}
    let vp = p.visitProb;
    if (isNew && streak >= 3) vp *= 1.15;
    if (isNew && day % 7 >= 3 && day % 7 <= 5) vp *= 1.10;

    if (rand() < vp) {{
      visits++;
      const s = Math.max(3, p.basket + (rand() * 2.5 - 1.0));
      spend += s;
      let earned = Math.floor(s * starsPerPound);

      if (isNew && wwDone && wwVisits < 3) {{
        earned += 25;
        wwVisits++;
      }}
      if (isNew && day % 7 === 6 && rand() < 0.4) earned += 25;

      if (day === lastVisitDay + 1) {{
        streak++;
      }} else {{
        streak = 1;
      }}
      if (streak > longestStreak) longestStreak = streak;

      if (isNew && STREAK_MILESTONES[streak]) earned += STREAK_MILESTONES[streak];

      stars += earned;
      lastVisitDay = day;

      while (stars >= rewardCost) {{ rewards++; stars -= rewardCost; }}
    }} else {{
      if (day > lastVisitDay + 1) streak = 0;
    }}
  }}

  const activeDays = churned ? churnDay : days;
  return {{ visits, spend, stars, rewards, streak: longestStreak, churned, churnDay, activeDays,
    visitsPerWeek: activeDays > 0 ? (visits / activeDays) * 7 : 0 }};
}}

function runSimulation() {{
  const nCustomers = parseInt(document.getElementById("simCustomers").value);
  const days = parseInt(document.getElementById("simDays").value);
  const seed = parseInt(document.getElementById("simSeed").value) || 42;
  const rand = seededRandom(seed);

  const results = {{ old: {{}}, new_: {{}} }};
  let totalOldVisits=0, totalNewVisits=0, totalOldSpend=0, totalNewSpend=0;
  let totalOldRewards=0, totalNewRewards=0, totalOldRetained=0, totalNewRetained=0;
  let totalCustomers = 0;

  SEGMENTS.forEach(seg => {{
    const n = Math.round(nCustomers * seg.pct);
    totalCustomers += n;
    const oldRes = [], newRes = [];
    for (let i = 0; i < n; i++) {{
      oldRes.push(simulateJourney(seg, days, "old", rand));
      newRes.push(simulateJourney(seg, days, "new", rand));
    }}
    const agg = (arr) => ({{
      n: arr.length,
      avgVisitsWeek: arr.reduce((s,r) => s + r.visitsPerWeek, 0) / arr.length,
      avgSpend: arr.reduce((s,r) => s + r.spend, 0) / arr.length,
      totalRewards: arr.reduce((s,r) => s + r.rewards, 0),
      retention: arr.filter(r => !r.churned).length / arr.length * 100,
      avgStreak: arr.reduce((s,r) => s + r.streak, 0) / arr.length,
      totalVisits: arr.reduce((s,r) => s + r.visits, 0),
      totalSpend: arr.reduce((s,r) => s + r.spend, 0),
    }});
    results.old[seg.name] = agg(oldRes);
    results.new_[seg.name] = agg(newRes);
    totalOldVisits += results.old[seg.name].totalVisits;
    totalNewVisits += results.new_[seg.name].totalVisits;
    totalOldSpend += results.old[seg.name].totalSpend;
    totalNewSpend += results.new_[seg.name].totalSpend;
    totalOldRewards += results.old[seg.name].totalRewards;
    totalNewRewards += results.new_[seg.name].totalRewards;
    totalOldRetained += oldRes.filter(r => !r.churned).length;
    totalNewRetained += newRes.filter(r => !r.churned).length;
  }});

  // Display results
  const simResults = document.getElementById("simResults");
  simResults.classList.remove("hidden");

  const visitChange = ((totalNewVisits - totalOldVisits) / Math.max(1, totalOldVisits) * 100).toFixed(1);
  const spendChange = ((totalNewSpend - totalOldSpend) / Math.max(1, totalOldSpend) * 100).toFixed(1);
  const rewardChange = ((totalNewRewards - totalOldRewards) / Math.max(1, totalOldRewards) * 100).toFixed(1);

  document.getElementById("simStats").innerHTML =
    statCard("+" + visitChange + "%", "Visit Uplift") +
    statCard("+" + spendChange + "%", "Revenue Uplift") +
    statCard("+" + rewardChange + "%", "Reward Redemptions") +
    statCard(((totalOldRetained/totalCustomers)*100).toFixed(0) + "% &rarr; " + ((totalNewRetained/totalCustomers)*100).toFixed(0) + "%", "Retention") +
    statCard("GBP " + totalNewSpend.toFixed(0), "Total Revenue (New)");

  // Table
  const thead = document.querySelector("#simTable thead");
  const tbody = document.querySelector("#simTable tbody");
  thead.innerHTML = "<tr><th>Segment</th><th>N</th><th>Visits/wk (Old)</th><th>Visits/wk (New)</th><th>Spend (Old)</th><th>Spend (New)</th><th>Rewards (Old)</th><th>Rewards (New)</th><th>Retention (Old)</th><th>Retention (New)</th></tr>";
  tbody.innerHTML = "";
  SEGMENTS.forEach(seg => {{
    const o = results.old[seg.name], n = results.new_[seg.name];
    tbody.innerHTML += "<tr>" +
      "<td><strong>" + seg.name + "</strong></td>" +
      "<td>" + o.n + "</td>" +
      "<td>" + o.avgVisitsWeek.toFixed(1) + "</td>" +
      "<td class='highlight'>" + n.avgVisitsWeek.toFixed(1) + "</td>" +
      "<td>GBP " + o.avgSpend.toFixed(0) + "</td>" +
      "<td class='highlight'>GBP " + n.avgSpend.toFixed(0) + "</td>" +
      "<td>" + o.totalRewards + "</td>" +
      "<td class='highlight'>" + n.totalRewards + "</td>" +
      "<td>" + o.retention.toFixed(0) + "%</td>" +
      "<td class='highlight'>" + n.retention.toFixed(0) + "%</td>" +
      "</tr>";
  }});

  // Chart (CSS bars)
  const chart = document.getElementById("simChart");
  let chartHTML = '<div class="bar-chart">';
  SEGMENTS.forEach(seg => {{
    const o = results.old[seg.name], n = results.new_[seg.name];
    const maxSpend = Math.max(n.avgSpend, o.avgSpend, 1);
    chartHTML += '<div class="bar-group"><div class="bar-label">' + seg.name + '</div>' +
      '<div class="bar-pair">' +
      '<div class="bar old" style="width:' + (o.avgSpend/maxSpend*100) + '%"><span>GBP ' + o.avgSpend.toFixed(0) + '</span></div>' +
      '<div class="bar new" style="width:' + (n.avgSpend/maxSpend*100) + '%"><span>GBP ' + n.avgSpend.toFixed(0) + '</span></div>' +
      '</div></div>';
  }});
  chartHTML += '<div style="display:flex;gap:20px;margin-top:12px;font-size:13px;"><span><span class="bar-legend old-legend"></span> Old (BeanPoints)</span><span><span class="bar-legend new-legend"></span> New (NorthStar)</span></div></div>';
  chart.innerHTML = chartHTML;

  // Sample journeys
  const journeys = document.getElementById("simJourneys");
  let jHTML = '';
  SEGMENTS.forEach(seg => {{
    const oldJ = simulateJourney(seg, 30, "old", seededRandom(seed + 1));
    const newJ = simulateJourney(seg, 30, "new", seededRandom(seed + 1));
    jHTML += '<div class="card"><h4>' + seg.name + ' (30-day sample)</h4>' +
      '<div class="journey-compare">' +
      journeyCard("Old (BeanPoints)", oldJ) +
      journeyCard("New (NorthStar)", newJ) +
      '</div></div>';
  }});
  journeys.innerHTML = jHTML;

  simResults.scrollIntoView({{ behavior: 'smooth' }});
}}

function statCard(value, label) {{
  return '<div class="stat-card"><div class="stat-value">' + value + '</div><div class="stat-label">' + label + '</div></div>';
}}

function journeyCard(title, j) {{
  return '<div class="journey-half"><strong>' + title + '</strong>' +
    '<div class="journey-stat">Visits: ' + j.visits + '</div>' +
    '<div class="journey-stat">Spend: GBP ' + j.spend.toFixed(2) + '</div>' +
    '<div class="journey-stat">Rewards: ' + j.rewards + '</div>' +
    '<div class="journey-stat">Longest streak: ' + j.streak + ' days</div>' +
    '<div class="journey-stat">' + (j.churned ? 'Churned day ' + j.churnDay : 'Still active') + '</div>' +
    '</div>';
}}

// === INIT ===
document.addEventListener("DOMContentLoaded", function() {{
  initContent();
  handleHash();
}});
</script>
</body>
</html>'''


# ---------------------------------------------------------------------------
# CSS
# ---------------------------------------------------------------------------

CSS = """
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
:root {
  --bg: #f8f6f3; --surface: #ffffff; --sidebar-bg: #1e293b; --sidebar-text: #cbd5e1;
  --sidebar-active: #f59e0b; --text: #334155; --text-light: #64748b; --accent: #92400e;
  --border: #e2e8f0; --radius: 12px;
  --shadow: 0 1px 3px rgba(0,0,0,.08), 0 1px 2px rgba(0,0,0,.06);
  --shadow-lg: 0 10px 15px -3px rgba(0,0,0,.1), 0 4px 6px -4px rgba(0,0,0,.1);
}
body { font-family: 'Segoe UI', system-ui, -apple-system, sans-serif; background: var(--bg); color: var(--text); line-height: 1.6; display: flex; min-height: 100vh; }

/* Sidebar */
.sidebar { width: 260px; min-height: 100vh; background: var(--sidebar-bg); color: var(--sidebar-text); flex-shrink: 0; position: fixed; top: 0; left: 0; bottom: 0; overflow-y: auto; z-index: 200; }
.sidebar-brand { padding: 24px 20px 16px; border-bottom: 1px solid rgba(255,255,255,.08); }
.sidebar-brand h1 { font-size: 17px; color: #f8fafc; font-weight: 700; }
.sidebar-brand .subtitle { font-size: 11px; color: var(--sidebar-active); font-weight: 600; text-transform: uppercase; letter-spacing: 1.2px; margin-top: 3px; }
.sidebar nav { padding: 12px 0; }
.nav-section { font-size: 10px; text-transform: uppercase; letter-spacing: 1.5px; color: #475569; padding: 14px 20px 6px; font-weight: 600; }
.nav-link { display: flex; align-items: center; gap: 10px; padding: 9px 20px; color: var(--sidebar-text); text-decoration: none; font-size: 13px; transition: all .15s; border-left: 3px solid transparent; }
.nav-link:hover { background: rgba(255,255,255,.06); color: #f8fafc; }
.nav-link.active { background: rgba(245,158,11,.08); color: var(--sidebar-active); border-left-color: var(--sidebar-active); font-weight: 600; }
.nav-icon { width: 18px; text-align: center; font-size: 13px; }
.dot { width: 8px; height: 8px; border-radius: 50%; display: inline-block; }

/* Main */
.main { flex: 1; margin-left: 260px; padding: 28px 36px; max-width: 1100px; }
.hidden { display: none !important; }
.page-header { margin-bottom: 28px; }
.page-header h1 { font-size: 26px; font-weight: 700; color: #0f172a; display: flex; align-items: center; gap: 12px; }
.breadcrumb { font-size: 13px; color: var(--text-light); margin-bottom: 4px; }
.breadcrumb a { color: var(--accent); text-decoration: none; }
.subtitle-text { color: var(--text-light); margin-top: 4px; font-size: 14px; }
.section-heading { font-size: 18px; margin: 24px 0 14px; color: #0f172a; }

/* Stats */
.stats-row { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 14px; margin-bottom: 24px; }
.stat-card { background: var(--surface); border-radius: var(--radius); border: 1px solid var(--border); padding: 18px; text-align: center; }
.stat-value { font-size: 28px; font-weight: 800; color: #0f172a; letter-spacing: -1px; }
.stat-label { font-size: 11px; color: var(--text-light); text-transform: uppercase; letter-spacing: .8px; margin-top: 2px; }

/* Cards */
.card { background: var(--surface); border-radius: var(--radius); box-shadow: var(--shadow); border: 1px solid var(--border); padding: 22px; margin-bottom: 18px; transition: box-shadow .2s; }
.card:hover { box-shadow: var(--shadow-lg); }
.card-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 18px; margin-bottom: 20px; }

/* Phase cards */
.phase-card { position: relative; overflow: hidden; cursor: pointer; text-decoration: none; color: inherit; display: block; }
.phase-stripe { position: absolute; top: 0; left: 0; bottom: 0; width: 5px; }
.phase-head { display: flex; align-items: center; gap: 12px; margin-bottom: 10px; padding-left: 10px; }
.phase-num { width: 38px; height: 38px; border-radius: 9px; display: flex; align-items: center; justify-content: center; font-size: 17px; font-weight: 700; color: white; }
.phase-num-inline { width: 40px; height: 40px; border-radius: 10px; display: inline-flex; align-items: center; justify-content: center; font-size: 18px; font-weight: 700; color: white; }
.phase-head h3 { font-size: 15px; font-weight: 700; color: #0f172a; }
.agent-label { font-size: 12px; color: var(--text-light); }
.phase-body { font-size: 13px; color: var(--text-light); padding-left: 10px; line-height: 1.5; }
.badge-complete { display: inline-block; font-size: 10px; font-weight: 600; text-transform: uppercase; letter-spacing: .5px; padding: 3px 10px; border-radius: 100px; background: #dcfce7; color: #166534; margin-top: 10px; margin-left: 10px; }

/* Buttons */
.btn { display: inline-flex; align-items: center; gap: 8px; padding: 9px 20px; border-radius: 8px; font-size: 14px; font-weight: 600; cursor: pointer; border: none; transition: all .15s; text-decoration: none; color: white; }
.btn-accent { background: var(--accent); }
.btn-accent:hover { background: #78350f; }
.btn-green { background: #059669; }
.btn-green:hover { background: #047857; }
.btn-secondary { background: #e2e8f0; color: #334155; }
.btn-secondary:hover { background: #cbd5e1; }
.quick-actions { display: flex; gap: 12px; flex-wrap: wrap; }

/* Document viewer */
.doc-container { background: var(--surface); border-radius: var(--radius); border: 1px solid var(--border); box-shadow: var(--shadow); overflow: hidden; margin-bottom: 20px; }
.doc-toolbar { padding: 12px 20px; background: #f8fafc; border-bottom: 1px solid var(--border); }
.doc-path { font-family: 'Cascadia Code', Consolas, monospace; font-size: 12px; color: var(--text-light); }
.doc-content { padding: 28px; max-width: 100%; overflow-x: auto; }
.doc-content h1 { font-size: 22px; margin: 20px 0 10px; color: #0f172a; border-bottom: 2px solid var(--border); padding-bottom: 6px; }
.doc-content h2 { font-size: 18px; margin: 18px 0 8px; color: #1e293b; }
.doc-content h3 { font-size: 15px; margin: 14px 0 6px; color: #334155; }
.doc-content p { margin: 6px 0; font-size: 14px; }
.doc-content table { border-collapse: collapse; width: 100%; margin: 14px 0; font-size: 13px; }
.doc-content th { background: #1e293b; color: white; padding: 8px 12px; text-align: left; font-weight: 600; font-size: 12px; }
.doc-content td { padding: 7px 12px; border-bottom: 1px solid var(--border); font-size: 13px; }
.doc-content tr:nth-child(even) { background: #f8fafc; }
.doc-content code { background: #f1f5f9; padding: 2px 5px; border-radius: 4px; font-size: 12px; font-family: 'Cascadia Code', Consolas, monospace; }
.doc-content pre { background: #1e293b; color: #e2e8f0; padding: 18px; border-radius: 8px; overflow-x: auto; margin: 14px 0; font-size: 12px; line-height: 1.5; }
.doc-content pre code { background: transparent; color: inherit; padding: 0; }
.doc-content ul, .doc-content ol { padding-left: 22px; margin: 6px 0; font-size: 14px; }
.doc-content li { margin: 3px 0; }
.doc-content blockquote { border-left: 4px solid var(--accent); padding: 10px 18px; background: #fef3c7; margin: 14px 0; border-radius: 0 8px 8px 0; }
.doc-content hr { border: none; border-top: 2px solid var(--border); margin: 20px 0; }

/* Tabs */
.tabs { display: flex; gap: 0; border-bottom: 2px solid var(--border); margin-bottom: 0; overflow-x: auto; flex-wrap: nowrap; }
.tab { padding: 9px 16px; font-size: 13px; font-weight: 600; color: var(--text-light); cursor: pointer; border-bottom: 2px solid transparent; margin-bottom: -2px; transition: all .15s; background: none; border-top: none; border-left: none; border-right: none; white-space: nowrap; }
.tab:hover { color: var(--text); }
.tab.active { color: var(--accent); border-bottom-color: var(--accent); }

/* Terminal */
.terminal-container { margin-bottom: 20px; }
.terminal { background: #0f172a; color: #a5f3fc; font-family: 'Cascadia Code', Consolas, monospace; font-size: 12px; padding: 20px; max-height: 600px; overflow: auto; white-space: pre-wrap; word-break: break-word; line-height: 1.5; border-radius: 0 0 var(--radius) var(--radius); border: 1px solid var(--border); border-top: none; margin: 0; }

/* Simulation */
.sim-controls { display: flex; align-items: end; gap: 20px; flex-wrap: wrap; }
.control-group { display: flex; flex-direction: column; gap: 4px; }
.control-group label { font-size: 12px; font-weight: 600; color: var(--text-light); text-transform: uppercase; letter-spacing: .5px; }
.control-group input[type="range"] { width: 180px; accent-color: #059669; }
.control-group input[type="number"] { padding: 6px 10px; border: 1px solid var(--border); border-radius: 6px; font-size: 14px; }
.sim-table { width: 100%; border-collapse: collapse; font-size: 13px; }
.sim-table th { background: #1e293b; color: white; padding: 10px 12px; text-align: center; font-size: 12px; font-weight: 600; }
.sim-table th:first-child { text-align: left; }
.sim-table td { padding: 9px 12px; border-bottom: 1px solid var(--border); text-align: center; }
.sim-table td:first-child { text-align: left; }
.sim-table tr:nth-child(even) { background: #f8fafc; }
.sim-table .highlight { color: #059669; font-weight: 600; }

/* Bar chart */
.bar-chart { padding: 8px 0; }
.bar-group { margin-bottom: 14px; }
.bar-label { font-size: 13px; font-weight: 600; margin-bottom: 4px; }
.bar-pair { display: flex; flex-direction: column; gap: 3px; }
.bar { height: 26px; border-radius: 4px; display: flex; align-items: center; padding: 0 10px; font-size: 12px; font-weight: 600; color: white; min-width: 40px; transition: width .5s ease; }
.bar.old { background: #94a3b8; }
.bar.new { background: #059669; }
.bar-legend { display: inline-block; width: 14px; height: 14px; border-radius: 3px; vertical-align: middle; margin-right: 4px; }
.old-legend { background: #94a3b8; }
.new-legend { background: #059669; }

/* Journey cards */
.journey-compare { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-top: 10px; }
.journey-half { padding: 12px; background: #f8fafc; border-radius: 8px; }
.journey-half strong { display: block; margin-bottom: 6px; font-size: 13px; }
.journey-stat { font-size: 13px; color: var(--text-light); }

/* Footer */
.footer { margin-top: 40px; padding: 20px 0; border-top: 1px solid var(--border); text-align: center; font-size: 12px; color: var(--text-light); }

/* Mobile */
.mobile-header { display: none; position: fixed; top: 0; left: 0; right: 0; height: 52px; background: var(--sidebar-bg); color: white; padding: 0 16px; align-items: center; gap: 12px; z-index: 150; font-size: 14px; font-weight: 600; }
.hamburger { background: none; border: none; color: white; font-size: 24px; cursor: pointer; padding: 4px 8px; }
.overlay { position: fixed; inset: 0; background: rgba(0,0,0,.5); z-index: 180; }

@media (max-width: 900px) {
  .sidebar { transform: translateX(-100%); transition: transform .25s; }
  .sidebar.open { transform: translateX(0); }
  .mobile-header { display: flex; }
  .main { margin-left: 0; padding: 68px 16px 20px; }
  .card-grid { grid-template-columns: 1fr; }
  .stats-row { grid-template-columns: repeat(2, 1fr); }
  .sim-controls { flex-direction: column; align-items: stretch; }
  .control-group input[type="range"] { width: 100%; }
  .journey-compare { grid-template-columns: 1fr; }
  .tabs { gap: 0; }
  .tab { padding: 8px 10px; font-size: 12px; }
}
"""


if __name__ == "__main__":
    main()
