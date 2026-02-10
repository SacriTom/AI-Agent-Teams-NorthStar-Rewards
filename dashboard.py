"""
Team AWESOME — NorthStar Rewards Project Dashboard
====================================================
A web-based UI for exploring all project deliverables,
running simulations, and viewing reports.

Usage:
    python dashboard.py
    Then open http://localhost:5000 in your browser.
"""

import os
import sys
import subprocess
import json
from pathlib import Path

from flask import Flask, render_template_string, send_file, request, jsonify
import markdown

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
OUTPUTS_DIR = BASE_DIR / "outputs"
AGENTS_DIR = BASE_DIR / "agents"
TECH_BUILD_DIR = OUTPUTS_DIR / "03_technical_build"
COMMS_DIR = OUTPUTS_DIR / "04_communications"
TEMPLATES_DIR = COMMS_DIR / "templates"

app = Flask(__name__)

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def read_md(filepath):
    """Read a markdown file and return (raw_text, html)."""
    path = Path(filepath)
    if not path.exists():
        return "", "<p class='error'>File not found.</p>"
    raw = path.read_text(encoding="utf-8")
    html = markdown.markdown(raw, extensions=["tables", "fenced_code", "toc", "nl2br"])
    return raw, html


def run_script(script_path, timeout=60):
    """Run a Python script and capture its stdout/stderr."""
    try:
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(script_path)],
            capture_output=True,
            text=True,
            timeout=timeout,
            cwd=str(TECH_BUILD_DIR),
            encoding="utf-8",
            errors="replace",
        )
        return {
            "success": result.returncode == 0,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "returncode": result.returncode,
        }
    except subprocess.TimeoutExpired:
        return {"success": False, "stdout": "", "stderr": "Script timed out.", "returncode": -1}
    except Exception as e:
        return {"success": False, "stdout": "", "stderr": str(e), "returncode": -1}


# ---------------------------------------------------------------------------
# Project data
# ---------------------------------------------------------------------------

PHASES = [
    {
        "num": 1,
        "title": "Research",
        "agent": "Riley the Researcher",
        "agent_file": "01_researcher.md",
        "icon": "search",
        "color": "#2563eb",
        "tagline": "Discovery & As-Is Analysis",
        "summary": "Synthetic data for 51,340 members across 120 locations. 5 customer segments identified. 61% 'Free Drink Cliff' drop-off. 10 ranked root causes. GBP 8.6M revenue at risk.",
        "deliverables": [
            {"name": "Research Report", "path": "outputs/01_research_report.md", "type": "md"},
        ],
    },
    {
        "num": 2,
        "title": "Solution Design",
        "agent": "Dana the Designer",
        "agent_file": "02_designer.md",
        "icon": "palette",
        "color": "#7c3aed",
        "tagline": "To-Be Programme Blueprint",
        "summary": "NorthStar Rewards: 3-tier system, 4 Stars/GBP 1 earning rate, 7-level rewards catalogue, Welcome Week onboarding, gamification mechanics, MoSCoW prioritisation.",
        "deliverables": [
            {"name": "Solution Design", "path": "outputs/02_solution_design.md", "type": "md"},
        ],
    },
    {
        "num": 3,
        "title": "Technical Build",
        "agent": "Max the Maker",
        "agent_file": "03_maker.md",
        "icon": "code",
        "color": "#059669",
        "tagline": "Working Prototype Code",
        "summary": "4 Python modules + dashboard spec. 90-day simulation: +79% visits, +81% revenue, +943% reward engagement, retention 19% to 37%.",
        "deliverables": [
            {"name": "Data Models", "path": "outputs/03_technical_build/data_models.py", "type": "py", "runnable": True},
            {"name": "Loyalty Engine", "path": "outputs/03_technical_build/loyalty_engine.py", "type": "py", "runnable": True},
            {"name": "Challenge System", "path": "outputs/03_technical_build/challenge_system.py", "type": "py", "runnable": True},
            {"name": "Customer Simulation", "path": "outputs/03_technical_build/customer_simulation.py", "type": "py", "runnable": True},
            {"name": "Dashboard Spec", "path": "outputs/03_technical_build/dashboard_spec.md", "type": "md"},
            {"name": "Implementation Summary", "path": "outputs/03_technical_build/implementation_summary.md", "type": "md"},
        ],
    },
    {
        "num": 4,
        "title": "Communications",
        "agent": "Casey the Communicator",
        "agent_file": "04_communications.md",
        "icon": "megaphone",
        "color": "#d97706",
        "tagline": "Launch Strategy & Campaigns",
        "summary": "3-phase launch (Tease/Launch/Sustain). 'The Comeback' re-engagement campaign. 56+ templates. In-store playbook. 90-day content calendar.",
        "deliverables": [
            {"name": "Launch Strategy", "path": "outputs/04_communications/launch_strategy.md", "type": "md"},
            {"name": "Messaging Framework", "path": "outputs/04_communications/messaging_framework.md", "type": "md"},
            {"name": "Re-engagement Campaign", "path": "outputs/04_communications/re_engagement_campaign.md", "type": "md"},
            {"name": "Email Templates", "path": "outputs/04_communications/templates/email_templates.md", "type": "md"},
            {"name": "Push Notifications", "path": "outputs/04_communications/templates/push_notifications.md", "type": "md"},
            {"name": "In-App Messages", "path": "outputs/04_communications/templates/in_app_messages.md", "type": "md"},
            {"name": "SMS Templates", "path": "outputs/04_communications/templates/sms_templates.md", "type": "md"},
            {"name": "In-Store Playbook", "path": "outputs/04_communications/in_store_playbook.md", "type": "md"},
            {"name": "Content Calendar", "path": "outputs/04_communications/content_calendar.md", "type": "md"},
        ],
    },
    {
        "num": 5,
        "title": "Manager Review",
        "agent": "Morgan the Manager",
        "agent_file": "05_manager.md",
        "icon": "clipboard-check",
        "color": "#dc2626",
        "tagline": "Quality Assurance & Final Report",
        "summary": "Quality rated 9.0/10. Coherence: Excellent across all transitions. 3 open risks. 15 implementation recommendations. Full team retrospective.",
        "deliverables": [
            {"name": "Manager Report", "path": "outputs/05_manager_report.md", "type": "md"},
        ],
    },
]


# ---------------------------------------------------------------------------
# Templates
# ---------------------------------------------------------------------------

LAYOUT = r"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ title }} | Team AWESOME</title>
    <style>
        /* ---- Reset & Base ---- */
        *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
        :root {
            --bg: #f8f6f3;
            --surface: #ffffff;
            --sidebar-bg: #1e293b;
            --sidebar-text: #cbd5e1;
            --sidebar-active: #f59e0b;
            --text: #334155;
            --text-light: #64748b;
            --accent: #92400e;
            --accent-light: #fef3c7;
            --border: #e2e8f0;
            --radius: 12px;
            --shadow: 0 1px 3px rgba(0,0,0,.08), 0 1px 2px rgba(0,0,0,.06);
            --shadow-lg: 0 10px 15px -3px rgba(0,0,0,.1), 0 4px 6px -4px rgba(0,0,0,.1);
        }
        body {
            font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
            background: var(--bg);
            color: var(--text);
            line-height: 1.6;
            display: flex;
            min-height: 100vh;
        }

        /* ---- Sidebar ---- */
        .sidebar {
            width: 280px;
            min-height: 100vh;
            background: var(--sidebar-bg);
            color: var(--sidebar-text);
            padding: 0;
            flex-shrink: 0;
            position: fixed;
            top: 0;
            left: 0;
            bottom: 0;
            overflow-y: auto;
            z-index: 100;
        }
        .sidebar-brand {
            padding: 28px 24px 20px;
            border-bottom: 1px solid rgba(255,255,255,.08);
        }
        .sidebar-brand h1 {
            font-size: 18px;
            color: #f8fafc;
            font-weight: 700;
            letter-spacing: -0.3px;
        }
        .sidebar-brand .subtitle {
            font-size: 12px;
            color: var(--sidebar-active);
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-top: 4px;
        }
        .sidebar nav { padding: 16px 0; }
        .sidebar .nav-section {
            font-size: 11px;
            text-transform: uppercase;
            letter-spacing: 1.5px;
            color: #475569;
            padding: 16px 24px 8px;
            font-weight: 600;
        }
        .sidebar a {
            display: flex;
            align-items: center;
            gap: 12px;
            padding: 10px 24px;
            color: var(--sidebar-text);
            text-decoration: none;
            font-size: 14px;
            transition: all .15s;
            border-left: 3px solid transparent;
        }
        .sidebar a:hover {
            background: rgba(255,255,255,.06);
            color: #f8fafc;
        }
        .sidebar a.active {
            background: rgba(245,158,11,.08);
            color: var(--sidebar-active);
            border-left-color: var(--sidebar-active);
            font-weight: 600;
        }
        .sidebar .nav-icon {
            width: 20px;
            height: 20px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 14px;
        }
        .sidebar .phase-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            display: inline-block;
            margin-right: 4px;
        }

        /* ---- Main Content ---- */
        .main {
            flex: 1;
            margin-left: 280px;
            padding: 32px 40px;
            max-width: 1200px;
        }

        /* ---- Page Header ---- */
        .page-header {
            margin-bottom: 32px;
        }
        .page-header h1 {
            font-size: 28px;
            font-weight: 700;
            color: #0f172a;
            letter-spacing: -0.5px;
        }
        .page-header .breadcrumb {
            font-size: 13px;
            color: var(--text-light);
            margin-bottom: 4px;
        }
        .page-header .breadcrumb a { color: var(--accent); text-decoration: none; }

        /* ---- Cards ---- */
        .card {
            background: var(--surface);
            border-radius: var(--radius);
            box-shadow: var(--shadow);
            border: 1px solid var(--border);
            padding: 24px;
            margin-bottom: 20px;
            transition: box-shadow .2s;
        }
        .card:hover { box-shadow: var(--shadow-lg); }
        .card-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
            gap: 20px;
            margin-bottom: 24px;
        }

        /* ---- Phase Cards ---- */
        .phase-card {
            position: relative;
            overflow: hidden;
            cursor: pointer;
            text-decoration: none;
            color: inherit;
            display: block;
        }
        .phase-card .phase-stripe {
            position: absolute;
            top: 0; left: 0; bottom: 0;
            width: 5px;
        }
        .phase-card .phase-header {
            display: flex;
            align-items: center;
            gap: 14px;
            margin-bottom: 12px;
            padding-left: 12px;
        }
        .phase-card .phase-num {
            width: 40px;
            height: 40px;
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 18px;
            font-weight: 700;
            color: white;
        }
        .phase-card .phase-info h3 {
            font-size: 16px;
            font-weight: 700;
            color: #0f172a;
        }
        .phase-card .phase-info .agent {
            font-size: 13px;
            color: var(--text-light);
        }
        .phase-card .phase-body {
            font-size: 13px;
            color: var(--text-light);
            padding-left: 12px;
            line-height: 1.55;
        }
        .phase-card .badge {
            display: inline-block;
            font-size: 11px;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: .5px;
            padding: 3px 10px;
            border-radius: 100px;
            background: #dcfce7;
            color: #166534;
            margin-top: 12px;
            margin-left: 12px;
        }

        /* ---- Stats Row ---- */
        .stats-row {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
            gap: 16px;
            margin-bottom: 28px;
        }
        .stat-card {
            background: var(--surface);
            border-radius: var(--radius);
            border: 1px solid var(--border);
            padding: 20px;
            text-align: center;
        }
        .stat-card .stat-value {
            font-size: 32px;
            font-weight: 800;
            color: #0f172a;
            letter-spacing: -1px;
        }
        .stat-card .stat-label {
            font-size: 12px;
            color: var(--text-light);
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-top: 4px;
        }

        /* ---- Document Viewer ---- */
        .doc-container {
            background: var(--surface);
            border-radius: var(--radius);
            border: 1px solid var(--border);
            box-shadow: var(--shadow);
            overflow: hidden;
        }
        .doc-toolbar {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 14px 24px;
            background: #f8fafc;
            border-bottom: 1px solid var(--border);
        }
        .doc-toolbar .doc-path {
            font-family: 'Cascadia Code', 'Consolas', monospace;
            font-size: 13px;
            color: var(--text-light);
        }
        .doc-content {
            padding: 32px;
            max-width: 100%;
            overflow-x: auto;
        }
        .doc-content h1 { font-size: 24px; margin: 24px 0 12px; color: #0f172a; border-bottom: 2px solid var(--border); padding-bottom: 8px; }
        .doc-content h2 { font-size: 20px; margin: 20px 0 10px; color: #1e293b; }
        .doc-content h3 { font-size: 16px; margin: 16px 0 8px; color: #334155; }
        .doc-content p { margin: 8px 0; }
        .doc-content table { border-collapse: collapse; width: 100%; margin: 16px 0; font-size: 14px; }
        .doc-content th { background: #1e293b; color: white; padding: 10px 14px; text-align: left; font-weight: 600; font-size: 13px; }
        .doc-content td { padding: 9px 14px; border-bottom: 1px solid var(--border); }
        .doc-content tr:nth-child(even) { background: #f8fafc; }
        .doc-content code { background: #f1f5f9; padding: 2px 6px; border-radius: 4px; font-size: 13px; font-family: 'Cascadia Code', 'Consolas', monospace; }
        .doc-content pre { background: #1e293b; color: #e2e8f0; padding: 20px; border-radius: 8px; overflow-x: auto; margin: 16px 0; }
        .doc-content pre code { background: transparent; color: inherit; padding: 0; }
        .doc-content ul, .doc-content ol { padding-left: 24px; margin: 8px 0; }
        .doc-content li { margin: 4px 0; }
        .doc-content blockquote { border-left: 4px solid var(--accent); padding: 12px 20px; background: var(--accent-light); margin: 16px 0; border-radius: 0 8px 8px 0; }
        .doc-content hr { border: none; border-top: 2px solid var(--border); margin: 24px 0; }

        /* ---- Script Runner ---- */
        .runner-panel {
            background: var(--surface);
            border-radius: var(--radius);
            border: 1px solid var(--border);
            box-shadow: var(--shadow);
            overflow: hidden;
            margin-bottom: 24px;
        }
        .runner-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 16px 24px;
            background: #f8fafc;
            border-bottom: 1px solid var(--border);
        }
        .runner-header h3 { font-size: 15px; font-weight: 600; }
        .btn {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 8px 20px;
            border-radius: 8px;
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
            border: none;
            transition: all .15s;
            text-decoration: none;
        }
        .btn-primary {
            background: #059669;
            color: white;
        }
        .btn-primary:hover { background: #047857; }
        .btn-primary:disabled {
            background: #94a3b8;
            cursor: not-allowed;
        }
        .btn-secondary {
            background: #e2e8f0;
            color: #334155;
        }
        .btn-secondary:hover { background: #cbd5e1; }
        .btn-accent {
            background: var(--accent);
            color: white;
        }
        .btn-accent:hover { background: #78350f; }
        .terminal {
            background: #0f172a;
            color: #a5f3fc;
            font-family: 'Cascadia Code', 'Consolas', monospace;
            font-size: 13px;
            padding: 20px 24px;
            min-height: 120px;
            max-height: 600px;
            overflow: auto;
            white-space: pre-wrap;
            word-break: break-word;
            line-height: 1.5;
        }
        .terminal .error { color: #fca5a5; }
        .terminal .info { color: #94a3b8; font-style: italic; }
        .spinner {
            display: inline-block;
            width: 16px;
            height: 16px;
            border: 2px solid rgba(255,255,255,.3);
            border-top-color: white;
            border-radius: 50%;
            animation: spin .6s linear infinite;
        }
        @keyframes spin { to { transform: rotate(360deg); } }

        /* ---- Deliverables List ---- */
        .deliverable-list { list-style: none; }
        .deliverable-item {
            display: flex;
            align-items: center;
            gap: 12px;
            padding: 12px 16px;
            border-bottom: 1px solid var(--border);
            transition: background .1s;
        }
        .deliverable-item:last-child { border-bottom: none; }
        .deliverable-item:hover { background: #f8fafc; }
        .deliverable-item .file-icon {
            width: 36px;
            height: 36px;
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 14px;
            font-weight: 700;
            color: white;
            flex-shrink: 0;
        }
        .deliverable-item .file-icon.md { background: #2563eb; }
        .deliverable-item .file-icon.py { background: #059669; }
        .deliverable-item .file-icon.pdf { background: #dc2626; }
        .deliverable-item .file-info { flex: 1; }
        .deliverable-item .file-info .name { font-weight: 600; font-size: 14px; }
        .deliverable-item .file-info .path { font-size: 12px; color: var(--text-light); font-family: monospace; }
        .deliverable-item .actions { display: flex; gap: 8px; }
        .deliverable-item .actions a {
            padding: 6px 14px;
            border-radius: 6px;
            font-size: 12px;
            font-weight: 600;
            text-decoration: none;
            transition: all .15s;
        }
        .deliverable-item .actions .view-btn { background: #eff6ff; color: #2563eb; }
        .deliverable-item .actions .view-btn:hover { background: #dbeafe; }
        .deliverable-item .actions .run-btn { background: #ecfdf5; color: #059669; }
        .deliverable-item .actions .run-btn:hover { background: #d1fae5; }

        /* ---- Tabs ---- */
        .tabs {
            display: flex;
            gap: 0;
            border-bottom: 2px solid var(--border);
            margin-bottom: 24px;
        }
        .tab {
            padding: 10px 20px;
            font-size: 14px;
            font-weight: 600;
            color: var(--text-light);
            cursor: pointer;
            border-bottom: 2px solid transparent;
            margin-bottom: -2px;
            transition: all .15s;
            background: none;
            border-top: none;
            border-left: none;
            border-right: none;
        }
        .tab:hover { color: var(--text); }
        .tab.active {
            color: var(--accent);
            border-bottom-color: var(--accent);
        }
        .tab-panel { display: none; }
        .tab-panel.active { display: block; }

        /* ---- Footer ---- */
        .footer {
            margin-top: 48px;
            padding: 24px 0;
            border-top: 1px solid var(--border);
            text-align: center;
            font-size: 13px;
            color: var(--text-light);
        }

        /* ---- Mobile ---- */
        @media (max-width: 900px) {
            .sidebar { display: none; }
            .main { margin-left: 0; padding: 20px; }
            .card-grid { grid-template-columns: 1fr; }
            .stats-row { grid-template-columns: repeat(2, 1fr); }
        }
    </style>
</head>
<body>
    <!-- Sidebar -->
    <aside class="sidebar">
        <div class="sidebar-brand">
            <h1>NorthStar Rewards</h1>
            <div class="subtitle">Team AWESOME</div>
        </div>
        <nav>
            <div class="nav-section">Overview</div>
            <a href="/" class="{{ 'active' if active == 'home' else '' }}">
                <span class="nav-icon">&#9733;</span> Dashboard
            </a>
            <a href="/pdf" class="{{ 'active' if active == 'pdf' else '' }}">
                <span class="nav-icon">&#128196;</span> PDF Report
            </a>

            <div class="nav-section">Phases</div>
            <a href="/phase/1" class="{{ 'active' if active == 'phase1' else '' }}">
                <span class="phase-dot" style="background:#2563eb"></span>
                <span>1 &mdash; Research</span>
            </a>
            <a href="/phase/2" class="{{ 'active' if active == 'phase2' else '' }}">
                <span class="phase-dot" style="background:#7c3aed"></span>
                <span>2 &mdash; Design</span>
            </a>
            <a href="/phase/3" class="{{ 'active' if active == 'phase3' else '' }}">
                <span class="phase-dot" style="background:#059669"></span>
                <span>3 &mdash; Build</span>
            </a>
            <a href="/phase/4" class="{{ 'active' if active == 'phase4' else '' }}">
                <span class="phase-dot" style="background:#d97706"></span>
                <span>4 &mdash; Communications</span>
            </a>
            <a href="/phase/5" class="{{ 'active' if active == 'phase5' else '' }}">
                <span class="phase-dot" style="background:#dc2626"></span>
                <span>5 &mdash; Manager Review</span>
            </a>

            <div class="nav-section">Tools</div>
            <a href="/run" class="{{ 'active' if active == 'run' else '' }}">
                <span class="nav-icon">&#9654;</span> Run Scripts
            </a>
            <a href="/agents" class="{{ 'active' if active == 'agents' else '' }}">
                <span class="nav-icon">&#128101;</span> Agent Profiles
            </a>
            <a href="/project-state" class="{{ 'active' if active == 'state' else '' }}">
                <span class="nav-icon">&#128203;</span> Project State
            </a>
        </nav>
    </aside>

    <!-- Main Content -->
    <main class="main">
        {% block content %}{% endblock %}

        <div class="footer">
            NorthSouth Coffee Loyalty Programme Recovery &mdash; Team AWESOME &mdash; CE Masters, AI Agent Teams
        </div>
    </main>

    {% block scripts %}{% endblock %}
</body>
</html>
"""

# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------

HOME_PAGE = (
    r"""{% extends "layout" %}"""
    r"""{% block content %}
    <div class="page-header">
        <h1>Project Dashboard</h1>
        <p style="color:var(--text-light); margin-top:4px;">NorthSouth Coffee Loyalty Programme Recovery &mdash; All 5 phases complete</p>
    </div>

    <!-- Stats -->
    <div class="stats-row">
        <div class="stat-card">
            <div class="stat-value">9.0</div>
            <div class="stat-label">Quality Score /10</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">22</div>
            <div class="stat-label">Deliverables</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">5/5</div>
            <div class="stat-label">Phases Complete</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">+79%</div>
            <div class="stat-label">Visits (Simulated)</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">+81%</div>
            <div class="stat-label">Revenue (Simulated)</div>
        </div>
    </div>

    <!-- Phase Cards -->
    <h2 style="font-size:18px; margin-bottom:16px; color:#0f172a;">Workflow Phases</h2>
    <div class="card-grid">
        {% for p in phases %}
        <a href="/phase/{{ p.num }}" class="card phase-card" style="text-decoration:none;">
            <div class="phase-stripe" style="background:{{ p.color }};"></div>
            <div class="phase-header">
                <div class="phase-num" style="background:{{ p.color }};">{{ p.num }}</div>
                <div class="phase-info">
                    <h3>{{ p.title }}</h3>
                    <span class="agent">{{ p.agent }}</span>
                </div>
            </div>
            <div class="phase-body">{{ p.summary }}</div>
            <span class="badge">COMPLETE</span>
        </a>
        {% endfor %}
    </div>

    <!-- Quick Links -->
    <h2 style="font-size:18px; margin: 28px 0 16px; color:#0f172a;">Quick Actions</h2>
    <div style="display:flex; gap:12px; flex-wrap:wrap;">
        <a href="/pdf" class="btn btn-accent">Download PDF Report</a>
        <a href="/run" class="btn btn-primary" style="background:#059669;">Run Simulation</a>
        <a href="/view/outputs/05_manager_report.md" class="btn btn-secondary">View Manager Report</a>
        <a href="/project-state" class="btn btn-secondary">Project State</a>
    </div>
    {% endblock %}"""
)


PHASE_PAGE = (
    r"""{% extends "layout" %}"""
    r"""{% block content %}
    <div class="page-header">
        <div class="breadcrumb"><a href="/">Dashboard</a> / Phase {{ phase.num }}</div>
        <h1 style="display:flex; align-items:center; gap:14px;">
            <span style="background:{{ phase.color }}; color:white; width:44px; height:44px; border-radius:10px; display:inline-flex; align-items:center; justify-content:center; font-size:20px;">{{ phase.num }}</span>
            {{ phase.title }}
        </h1>
        <p style="color:var(--text-light); margin-top:6px;">{{ phase.agent }} &mdash; {{ phase.tagline }}</p>
    </div>

    <div class="card" style="border-left: 4px solid {{ phase.color }};">
        <p style="font-size:14px;">{{ phase.summary }}</p>
    </div>

    <h2 style="font-size:18px; margin:24px 0 12px;">Deliverables</h2>
    <div class="card" style="padding:0;">
        <ul class="deliverable-list">
        {% for d in phase.deliverables %}
            <li class="deliverable-item">
                <div class="file-icon {{ d.type }}">{{ d.type | upper }}</div>
                <div class="file-info">
                    <div class="name">{{ d.name }}</div>
                    <div class="path">{{ d.path }}</div>
                </div>
                <div class="actions">
                    <a href="/view/{{ d.path }}" class="view-btn">View</a>
                    {% if d.get('runnable') %}
                    <a href="/run?script={{ d.path }}" class="run-btn">Run</a>
                    {% endif %}
                </div>
            </li>
        {% endfor %}
        </ul>
    </div>

    <!-- Agent Profile -->
    <h2 style="font-size:18px; margin:24px 0 12px;">Agent Profile</h2>
    <div class="doc-container">
        <div class="doc-toolbar">
            <span class="doc-path">agents/{{ phase.agent_file }}</span>
        </div>
        <div class="doc-content">{{ agent_html | safe }}</div>
    </div>
    {% endblock %}"""
)


VIEW_PAGE = (
    r"""{% extends "layout" %}"""
    r"""{% block content %}
    <div class="page-header">
        <div class="breadcrumb"><a href="/">Dashboard</a> / View Document</div>
        <h1>{{ doc_name }}</h1>
    </div>
    <div class="doc-container">
        <div class="doc-toolbar">
            <span class="doc-path">{{ doc_path }}</span>
            <div style="display:flex; gap:8px;">
                {% if is_py %}
                <a href="/run?script={{ doc_path }}" class="btn btn-primary" style="font-size:13px; padding:6px 16px;">Run Script</a>
                {% endif %}
            </div>
        </div>
        <div class="doc-content">{{ content | safe }}</div>
    </div>
    {% endblock %}"""
)


RUN_PAGE = (
    r"""{% extends "layout" %}"""
    r"""{% block content %}
    <div class="page-header">
        <div class="breadcrumb"><a href="/">Dashboard</a> / Run Scripts</div>
        <h1>Script Runner</h1>
        <p style="color:var(--text-light); margin-top:4px;">Execute the project's Python modules and view their output</p>
    </div>

    {% for script in scripts %}
    <div class="runner-panel" id="panel-{{ loop.index }}">
        <div class="runner-header">
            <div>
                <h3>{{ script.name }}</h3>
                <span style="font-size:12px; color:var(--text-light); font-family:monospace;">{{ script.path }}</span>
            </div>
            <button class="btn btn-primary run-btn-action"
                    data-script="{{ script.path }}"
                    data-target="output-{{ loop.index }}"
                    onclick="runScript(this)"
                    {{ 'data-autorun=true' if script.path == autorun else '' }}>
                &#9654; Run
            </button>
        </div>
        <div class="terminal" id="output-{{ loop.index }}">
            <span class="info">Click "Run" to execute this script...</span>
        </div>
    </div>
    {% endfor %}

    {% endblock %}"""
    r"""{% block scripts %}
    <script>
        async function runScript(btn) {
            const scriptPath = btn.dataset.script;
            const targetId = btn.dataset.target;
            const output = document.getElementById(targetId);

            btn.disabled = true;
            btn.innerHTML = '<span class="spinner"></span> Running...';
            output.innerHTML = '<span class="info">Executing ' + scriptPath + '...</span>\n';

            try {
                const resp = await fetch('/api/run', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({script: scriptPath})
                });
                const data = await resp.json();

                let html = '';
                if (data.stdout) html += data.stdout;
                if (data.stderr) html += '\n<span class="error">' + escapeHtml(data.stderr) + '</span>';
                if (!data.stdout && !data.stderr) html = '<span class="info">Script completed with no output.</span>';
                output.innerHTML = html;
            } catch(e) {
                output.innerHTML = '<span class="error">Error: ' + e.message + '</span>';
            }

            btn.disabled = false;
            btn.innerHTML = '&#9654; Run';
        }

        function escapeHtml(text) {
            const div = document.createElement('div');
            div.textContent = text;
            return div.innerHTML;
        }

        // Auto-run if directed
        document.addEventListener('DOMContentLoaded', function() {
            const autoBtn = document.querySelector('[data-autorun]');
            if (autoBtn) {
                autoBtn.scrollIntoView({behavior: 'smooth', block: 'center'});
                runScript(autoBtn);
            }
        });
    </script>
    {% endblock %}"""
)


AGENTS_PAGE = (
    r"""{% extends "layout" %}"""
    r"""{% block content %}
    <div class="page-header">
        <div class="breadcrumb"><a href="/">Dashboard</a> / Agents</div>
        <h1>Agent Profiles</h1>
        <p style="color:var(--text-light); margin-top:4px;">The 5 agents of Team AWESOME</p>
    </div>

    <div class="tabs">
        {% for a in agents %}
        <button class="tab {{ 'active' if loop.first else '' }}" onclick="switchTab(this, 'agent-{{ loop.index }}')">{{ a.name }}</button>
        {% endfor %}
    </div>

    {% for a in agents %}
    <div class="tab-panel {{ 'active' if loop.first else '' }}" id="agent-{{ loop.index }}">
        <div class="doc-container">
            <div class="doc-toolbar">
                <span class="doc-path">agents/{{ a.file }}</span>
            </div>
            <div class="doc-content">{{ a.html | safe }}</div>
        </div>
    </div>
    {% endfor %}

    {% endblock %}"""
    r"""{% block scripts %}
    <script>
        function switchTab(btn, panelId) {
            document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
            document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
            btn.classList.add('active');
            document.getElementById(panelId).classList.add('active');
        }
    </script>
    {% endblock %}"""
)


PDF_PAGE = (
    r"""{% extends "layout" %}"""
    r"""{% block content %}
    <div class="page-header">
        <div class="breadcrumb"><a href="/">Dashboard</a> / PDF Report</div>
        <h1>Project Report (PDF)</h1>
    </div>

    <div class="card" style="text-align:center; padding:48px;">
        <div style="font-size:64px; margin-bottom:16px;">&#128214;</div>
        <h2 style="font-size:22px; margin-bottom:8px;">Team AWESOME Project Report</h2>
        <p style="color:var(--text-light); margin-bottom:24px;">NorthSouth Coffee Loyalty Programme Recovery &mdash; Full consolidated report across all 5 phases</p>
        {% if pdf_exists %}
        <a href="/download/pdf" class="btn btn-accent" style="font-size:16px; padding:12px 32px;">Download PDF</a>
        <p style="color:var(--text-light); font-size:13px; margin-top:12px;">{{ pdf_size }}</p>
        {% else %}
        <p style="color:#dc2626; font-weight:600;">PDF not found. Run generate_report.py to create it.</p>
        <a href="/run?script=generate_report.py" class="btn btn-primary" style="margin-top:12px;">Generate PDF</a>
        {% endif %}
    </div>
    {% endblock %}"""
)


STATE_PAGE = (
    r"""{% extends "layout" %}"""
    r"""{% block content %}
    <div class="page-header">
        <div class="breadcrumb"><a href="/">Dashboard</a> / Project State</div>
        <h1>Project State</h1>
    </div>

    <div class="tabs">
        <button class="tab active" onclick="switchTab(this, 'panel-state')">PROJECT_STATE.md</button>
        <button class="tab" onclick="switchTab(this, 'panel-quick')">QUICKSTART.md</button>
    </div>

    <div class="tab-panel active" id="panel-state">
        <div class="doc-container">
            <div class="doc-toolbar"><span class="doc-path">PROJECT_STATE.md</span></div>
            <div class="doc-content">{{ state_html | safe }}</div>
        </div>
    </div>
    <div class="tab-panel" id="panel-quick">
        <div class="doc-container">
            <div class="doc-toolbar"><span class="doc-path">QUICKSTART.md</span></div>
            <div class="doc-content">{{ quick_html | safe }}</div>
        </div>
    </div>

    {% endblock %}"""
    r"""{% block scripts %}
    <script>
        function switchTab(btn, panelId) {
            document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
            document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
            btn.classList.add('active');
            document.getElementById(panelId).classList.add('active');
        }
    </script>
    {% endblock %}"""
)


# ---------------------------------------------------------------------------
# Jinja2 custom template loader to support {% extends "layout" %}
# ---------------------------------------------------------------------------

from jinja2 import BaseLoader, TemplateNotFound

class InlineLoader(BaseLoader):
    def __init__(self, templates):
        self.templates = templates

    def get_source(self, environment, template):
        if template in self.templates:
            source = self.templates[template]
            return source, template, lambda: True
        raise TemplateNotFound(template)


app.jinja_loader = InlineLoader({
    "layout": LAYOUT,
    "home": HOME_PAGE,
    "phase": PHASE_PAGE,
    "view": VIEW_PAGE,
    "run": RUN_PAGE,
    "agents": AGENTS_PAGE,
    "pdf": PDF_PAGE,
    "state": STATE_PAGE,
})


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.route("/")
def home():
    return render_template_string(
        r"""{% extends "home" %}""",
        title="Dashboard",
        active="home",
        phases=PHASES,
    )


@app.route("/phase/<int:num>")
def phase(num):
    if num < 1 or num > 5:
        return "Phase not found", 404
    p = PHASES[num - 1]
    agent_path = AGENTS_DIR / p["agent_file"]
    _, agent_html = read_md(agent_path)
    return render_template_string(
        r"""{% extends "phase" %}""",
        title=f"Phase {num}: {p['title']}",
        active=f"phase{num}",
        phase=p,
        agent_html=agent_html,
    )


@app.route("/view/<path:doc_path>")
def view_doc(doc_path):
    full_path = BASE_DIR / doc_path
    is_py = doc_path.endswith(".py")
    doc_name = Path(doc_path).stem.replace("_", " ").title()

    if is_py:
        raw = full_path.read_text(encoding="utf-8") if full_path.exists() else "File not found."
        content = f"<pre><code>{raw}</code></pre>"
    else:
        _, content = read_md(full_path)

    return render_template_string(
        r"""{% extends "view" %}""",
        title=doc_name,
        active="",
        doc_name=doc_name,
        doc_path=doc_path,
        content=content,
        is_py=is_py,
    )


RUNNABLE_SCRIPTS = [
    {
        "name": "Customer Simulation (90-day cohort comparison)",
        "path": "outputs/03_technical_build/customer_simulation.py",
    },
    {
        "name": "Loyalty Engine (Welcome Week demo & home screen)",
        "path": "outputs/03_technical_build/loyalty_engine.py",
    },
    {
        "name": "Challenge System (gamification demo)",
        "path": "outputs/03_technical_build/challenge_system.py",
    },
    {
        "name": "Data Models (schema & sample data)",
        "path": "outputs/03_technical_build/data_models.py",
    },
    {
        "name": "Generate PDF Report",
        "path": "generate_report.py",
    },
]


@app.route("/run")
def run_page():
    autorun = request.args.get("script", "")
    return render_template_string(
        r"""{% extends "run" %}""",
        title="Run Scripts",
        active="run",
        scripts=RUNNABLE_SCRIPTS,
        autorun=autorun,
    )


@app.route("/api/run", methods=["POST"])
def api_run():
    data = request.get_json()
    script_rel = data.get("script", "")

    # Security: only allow known scripts
    allowed = {s["path"] for s in RUNNABLE_SCRIPTS}
    if script_rel not in allowed:
        return jsonify({"success": False, "stdout": "", "stderr": "Script not allowed.", "returncode": -1})

    script_path = BASE_DIR / script_rel
    if not script_path.exists():
        return jsonify({"success": False, "stdout": "", "stderr": "Script not found.", "returncode": -1})

    result = run_script(script_path, timeout=120)
    return jsonify(result)


@app.route("/agents")
def agents_page():
    agent_files = [
        {"name": "Riley (Researcher)", "file": "01_researcher.md"},
        {"name": "Dana (Designer)", "file": "02_designer.md"},
        {"name": "Max (Maker)", "file": "03_maker.md"},
        {"name": "Casey (Communicator)", "file": "04_communications.md"},
        {"name": "Morgan (Manager)", "file": "05_manager.md"},
    ]
    for a in agent_files:
        _, a["html"] = read_md(AGENTS_DIR / a["file"])

    return render_template_string(
        r"""{% extends "agents" %}""",
        title="Agent Profiles",
        active="agents",
        agents=agent_files,
    )


@app.route("/pdf")
def pdf_page():
    pdf_path = OUTPUTS_DIR / "Team_AWESOME_Project_Report.pdf"
    pdf_exists = pdf_path.exists()
    pdf_size = ""
    if pdf_exists:
        size_kb = pdf_path.stat().st_size / 1024
        pdf_size = f"{size_kb:.0f} KB"
    return render_template_string(
        r"""{% extends "pdf" %}""",
        title="PDF Report",
        active="pdf",
        pdf_exists=pdf_exists,
        pdf_size=pdf_size,
    )


@app.route("/download/pdf")
def download_pdf():
    pdf_path = OUTPUTS_DIR / "Team_AWESOME_Project_Report.pdf"
    if not pdf_path.exists():
        return "PDF not found. Run generate_report.py first.", 404
    return send_file(pdf_path, as_attachment=True, download_name="Team_AWESOME_Project_Report.pdf")


@app.route("/project-state")
def project_state():
    _, state_html = read_md(BASE_DIR / "PROJECT_STATE.md")
    _, quick_html = read_md(BASE_DIR / "QUICKSTART.md")
    return render_template_string(
        r"""{% extends "state" %}""",
        title="Project State",
        active="state",
        state_html=state_html,
        quick_html=quick_html,
    )


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("=" * 60)
    print("  Team AWESOME — NorthStar Rewards Dashboard")
    print("  Open in browser: http://localhost:5000")
    print("=" * 60)
    app.run(debug=False, port=5000)
