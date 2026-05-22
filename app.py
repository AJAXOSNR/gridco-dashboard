"""
═══════════════════════════════════════════════════════════════════════════════
  GRIDCo PROJECT DASHBOARD — Streamlit (Modern Edition v2)
═══════════════════════════════════════════════════════════════════════════════

  Fixes applied:
    • Project list now renders properly (no more raw HTML showing)
    • Removed broken progress bar artifact at top
    • Visible sidebar collapse/expand button always shown
    • Charts now have white backgrounds, dark readable text, rounded borders
    • Real GRIDCo logo in sidebar (loaded from assets/)
    • Real director photo as avatar (loaded from assets/)

  ─── PROJECT LAYOUT ──────────────────────────────────────────────────────────
    app.py                  ← this file
    requirements.txt
    assets/
        gridco_logo.png     ← place GRIDCo logo here
        director_avatar.png ← place director photo here
    gridco_data.xlsx        ← auto-created on first save

  ─── QUICK START ─────────────────────────────────────────────────────────────
    pip install -r requirements.txt
    streamlit run app.py

═══════════════════════════════════════════════════════════════════════════════
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import base64
from datetime import datetime, date
from pathlib import Path

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE CONFIG
# ═══════════════════════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="GRIDCo Project Dashboard",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ═══════════════════════════════════════════════════════════════════════════════
# LOAD ASSETS (logo + director photo)
# ═══════════════════════════════════════════════════════════════════════════════
ASSETS_DIR = Path(__file__).parent / "assets" if "__file__" in dir() else Path("assets")

def load_asset_b64(filename):
    """Load an asset file and return base64 data URI."""
    path = ASSETS_DIR / filename
    if path.exists():
        with open(path, "rb") as f:
            return base64.b64encode(f.read()).decode("ascii")
    return None

LOGO_B64 = load_asset_b64("gridco_logo.png")
DIRECTOR_B64 = load_asset_b64("director_avatar.png")


# ═══════════════════════════════════════════════════════════════════════════════
# CUSTOM CSS
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800;900&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"], [class*="st-"], div, span, p, h1, h2, h3, h4, h5, h6, button, input, select, textarea {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
}
h1, h2, h3, h4 {
    font-family: 'Outfit', sans-serif !important;
    font-weight: 700 !important;
    letter-spacing: -0.02em;
}
.stApp { background: linear-gradient(180deg, #eef3ff 0%, #f4f5f9 100%); }

/* ── Hide Streamlit chrome BUT keep sidebar collapse button visible ────── */
#MainMenu, footer, header, .stDeployButton, [data-testid="stStatusWidget"] {
    visibility: hidden !important;
    display: none !important;
}

/* ── Visible sidebar collapse/expand button ─────────────────────────────── */
[data-testid="collapsedControl"] {
    visibility: visible !important;
    display: block !important;
    background: #0a1f5c !important;
    color: white !important;
    border-radius: 0.5rem !important;
    padding: 0.5rem !important;
    box-shadow: 0 4px 12px rgba(10, 31, 92, 0.3) !important;
    z-index: 999 !important;
    top: 1rem !important;
    left: 1rem !important;
}
[data-testid="collapsedControl"] svg {
    color: white !important;
    fill: white !important;
}
[data-testid="collapsedControl"]:hover {
    background: #1a2b4a !important;
}

/* Also keep the expanded-sidebar close button visible */
[data-testid="stSidebarCollapseButton"] {
    visibility: visible !important;
    display: flex !important;
}
[data-testid="stSidebarCollapseButton"] button {
    background: rgba(255,255,255,0.1) !important;
    color: white !important;
}

.main .block-container {
    padding: 1rem 1.5rem 2rem 1.5rem !important;
    max-width: 100% !important;
}
[data-testid="stHeader"] { background: transparent !important; }

/* ── Sidebar ──────────────────────────────────────────────────────────── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0a1f5c 0%, #1a2b4a 60%, #2d1b69 100%) !important;
    box-shadow: 4px 0 20px rgba(10, 31, 92, 0.15);
}
[data-testid="stSidebar"] > div { padding: 0 !important; }
[data-testid="stSidebar"] * { color: white !important; }
[data-testid="stSidebarNav"] { display: none !important; }

[data-testid="stSidebar"] .stRadio > div { gap: 0.4rem !important; }
[data-testid="stSidebar"] .stRadio label {
    padding: 0.85rem 1.25rem !important;
    border-radius: 0.75rem !important;
    transition: all 0.2s ease !important;
    font-size: 0.95rem !important;
    font-weight: 600 !important;
    background: transparent !important;
    cursor: pointer !important;
}
[data-testid="stSidebar"] .stRadio label:hover {
    background: rgba(255, 255, 255, 0.08) !important;
    transform: translateX(2px);
}
[data-testid="stSidebar"] .stRadio [data-baseweb="radio"] { display: none !important; }

/* ── KPI cards ─────────────────────────────────────────────────────── */
.kpi-card {
    background: white;
    border-radius: 1.25rem;
    padding: 1.5rem;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    border: 1px solid #f1f5f9;
    transition: all 0.25s ease;
    height: 100%;
}
.kpi-card:hover {
    box-shadow: 0 8px 24px rgba(0,0,0,0.08);
    transform: translateY(-3px);
}
.kpi-row { display: flex; align-items: flex-start; gap: 1rem; }
.kpi-icon {
    width: 56px; height: 56px;
    border-radius: 0.875rem;
    display: flex; align-items: center; justify-content: center;
    font-size: 28px; color: white;
    flex-shrink: 0;
}
.kpi-icon.blue { background: linear-gradient(135deg, #3b82f6, #2563eb); box-shadow: 0 6px 14px rgba(59, 130, 246, 0.35); }
.kpi-icon.green { background: linear-gradient(135deg, #10b981, #059669); box-shadow: 0 6px 14px rgba(16, 185, 129, 0.35); }
.kpi-icon.orange { background: linear-gradient(135deg, #f59e0b, #d97706); box-shadow: 0 6px 14px rgba(245, 158, 11, 0.35); }
.kpi-icon.red { background: linear-gradient(135deg, #ef4444, #dc2626); box-shadow: 0 6px 14px rgba(239, 68, 68, 0.35); }
.kpi-icon.purple { background: linear-gradient(135deg, #8b5cf6, #7c3aed); box-shadow: 0 6px 14px rgba(139, 92, 246, 0.35); }
.kpi-text { flex: 1; min-width: 0; }
.kpi-title {
    font-size: 0.7rem; font-weight: 800;
    letter-spacing: 0.08em; text-transform: uppercase;
}
.kpi-title.blue { color: #3b82f6; }
.kpi-title.green { color: #10b981; }
.kpi-title.orange { color: #f59e0b; }
.kpi-title.red { color: #ef4444; }
.kpi-title.purple { color: #8b5cf6; }
.kpi-value {
    font-family: 'Outfit', sans-serif;
    font-size: 2.5rem; font-weight: 800;
    color: #0a1f5c; line-height: 1;
    letter-spacing: -0.04em; margin: 0.15rem 0;
}
.kpi-subtitle { font-size: 0.85rem; color: #64748b; font-weight: 500; }

/* ── Director header ──────────────────────────────────────────────── */
.director-card {
    background: white;
    border-radius: 1.5rem;
    padding: 2.25rem 2.5rem;
    position: relative;
    overflow: hidden;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    margin-bottom: 1.5rem;
    min-height: 200px;
}
.director-card::before {
    content: '';
    position: absolute;
    right: -80px; top: -80px;
    width: 700px; height: 700px;
    background: conic-gradient(from 200deg at 100% 30%,
        transparent 0deg, transparent 70deg,
        rgba(244, 67, 54, 0.5) 75deg, rgba(244, 67, 54, 0.5) 90deg,
        rgba(255, 152, 0, 0.5) 95deg, rgba(255, 152, 0, 0.5) 110deg,
        rgba(255, 213, 79, 0.5) 115deg, rgba(255, 213, 79, 0.5) 130deg,
        rgba(139, 195, 74, 0.45) 135deg, rgba(139, 195, 74, 0.45) 150deg,
        rgba(76, 175, 80, 0.5) 155deg, rgba(76, 175, 80, 0.5) 170deg,
        transparent 175deg);
    filter: blur(20px);
    z-index: 0;
}
.director-content {
    display: flex; justify-content: space-between; align-items: center;
    position: relative; z-index: 2;
    flex-wrap: wrap; gap: 1rem;
}
.director-left { flex: 1; min-width: 280px; }
.director-title-text {
    font-family: 'Outfit', sans-serif;
    font-size: 3.25rem; font-weight: 800;
    color: #0a1f5c; letter-spacing: -0.035em;
    line-height: 1; margin: 0 0 0.5rem 0;
}
.director-subtitle-text { font-size: 1.15rem; color: #64748b; font-weight: 500; }
.director-right { display: flex; align-items: center; gap: 1.5rem; }
.director-meta { text-align: right; }
.director-role-label {
    font-size: 0.75rem; font-weight: 800;
    color: #dc2626; letter-spacing: 0.1em;
}
.director-name-text {
    font-family: 'Outfit', sans-serif;
    font-size: 1.5rem; font-weight: 700;
    color: #0a1f5c; margin: 0.25rem 0 0.5rem 0;
}
.director-quote-text {
    font-style: italic; font-size: 0.9rem;
    color: #475569; border-top: 2px solid #facc15;
    padding-top: 0.4rem; display: inline-block;
}
.director-avatar-img {
    width: 130px; height: 130px;
    border-radius: 50%;
    box-shadow: 0 12px 32px rgba(0,0,0,0.2);
    border: 4px solid white;
    object-fit: cover;
    flex-shrink: 0;
}

/* ── Status pills ──────────────────────────────────────────────────── */
.status-pill {
    display: inline-flex; align-items: center; gap: 0.35rem;
    padding: 0.4rem 0.95rem; border-radius: 9999px;
    font-size: 0.72rem; font-weight: 800;
    letter-spacing: 0.05em; text-transform: uppercase;
    white-space: nowrap;
}
.pill-ontrack { background: #d1fae5; color: #065f46; }
.pill-atrisk { background: #fef3c7; color: #92400e; }
.pill-behind { background: #fee2e2; color: #991b1b; }
.pill-complete { background: #dbeafe; color: #1e40af; }
.pill-planning { background: #e0e7ff; color: #3730a3; }

/* ── Progress bar ──────────────────────────────────────────────────── */
.progress-bar {
    width: 100%; height: 9px;
    background: #f1f5f9; border-radius: 9999px;
    overflow: hidden; margin-top: 0.4rem;
}
.progress-fill {
    height: 100%; border-radius: 9999px;
    transition: width 0.6s ease;
}
.progress-fill.green { background: linear-gradient(90deg, #10b981, #34d399); }
.progress-fill.blue { background: linear-gradient(90deg, #3b82f6, #60a5fa); }
.progress-fill.purple { background: linear-gradient(90deg, #8b5cf6, #a78bfa); }
.progress-fill.orange { background: linear-gradient(90deg, #f59e0b, #fbbf24); }
.progress-fill.red { background: linear-gradient(90deg, #ef4444, #f87171); }

/* ── Section header bar ────────────────────────────────────────────── */
.section-header-bar {
    background: linear-gradient(90deg, #1e3a8a, #2563eb);
    color: white;
    padding: 1.1rem 1.75rem;
    border-radius: 1.25rem 1.25rem 0 0;
    box-shadow: 0 2px 8px rgba(30, 58, 138, 0.15);
}
.section-header-title {
    font-family: 'Outfit', sans-serif;
    font-size: 1.6rem; font-weight: 800;
    letter-spacing: -0.01em; margin: 0;
}

/* ── Project rows ─────────────────────────────────────────────────── */
.project-rows-container {
    background: white;
    border-radius: 0 0 1.25rem 1.25rem;
    padding: 0.5rem;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    margin-bottom: 1.5rem;
}
.project-row {
    display: grid;
    grid-template-columns: 64px 1.4fr 1.7fr 1fr 1.3fr 90px 90px 130px;
    gap: 1.25rem;
    align-items: center;
    padding: 1.1rem 1.25rem;
    border-radius: 0.75rem;
    transition: background 0.15s ease;
}
.project-row:hover { background: #f8fafc; }
.project-row + .project-row { border-top: 1px solid #f1f5f9; }
.project-num-badge {
    width: 50px; height: 50px;
    border-radius: 0.875rem;
    display: flex; align-items: center; justify-content: center;
    font-family: 'Outfit', sans-serif;
    font-size: 1.35rem; font-weight: 800;
    color: white;
}
.badge-solar { background: linear-gradient(135deg, #3b82f6, #2563eb); box-shadow: 0 4px 10px rgba(59, 130, 246, 0.35); }
.badge-thermal { background: linear-gradient(135deg, #8b5cf6, #7c3aed); box-shadow: 0 4px 10px rgba(139, 92, 246, 0.35); }
.badge-transmission { background: linear-gradient(135deg, #f59e0b, #d97706); box-shadow: 0 4px 10px rgba(245, 158, 11, 0.35); }
.badge-substation { background: linear-gradient(135deg, #ef4444, #dc2626); box-shadow: 0 4px 10px rgba(239, 68, 68, 0.35); }
.badge-building { background: linear-gradient(135deg, #fb923c, #f97316); box-shadow: 0 4px 10px rgba(251, 146, 60, 0.35); }
.badge-scada { background: linear-gradient(135deg, #10b981, #059669); box-shadow: 0 4px 10px rgba(16, 185, 129, 0.35); }
.badge-other { background: linear-gradient(135deg, #64748b, #475569); }

.project-name-wrap { display: flex; align-items: center; gap: 0.85rem; }
.project-icon-box {
    width: 44px; height: 44px;
    border-radius: 0.75rem;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.4rem; flex-shrink: 0;
}
.project-icon-box.solar { background: rgba(59, 130, 246, 0.12); }
.project-icon-box.thermal { background: rgba(139, 92, 246, 0.12); }
.project-icon-box.transmission { background: rgba(245, 158, 11, 0.12); }
.project-icon-box.substation { background: rgba(239, 68, 68, 0.12); }
.project-icon-box.building { background: rgba(251, 146, 60, 0.12); }
.project-icon-box.scada { background: rgba(16, 185, 129, 0.12); }
.project-icon-box.other { background: rgba(100, 116, 139, 0.12); }
.project-name-text {
    font-family: 'Outfit', sans-serif;
    font-weight: 700; color: #0f172a;
    font-size: 0.95rem; line-height: 1.25;
}
.project-id-text {
    font-size: 0.7rem; color: #94a3b8;
    margin-top: 0.15rem; font-weight: 600;
    letter-spacing: 0.05em;
}
.project-scope-text { font-size: 0.83rem; color: #64748b; line-height: 1.4; }
.project-progress-pct {
    font-family: 'Outfit', sans-serif;
    font-size: 1.4rem; font-weight: 800;
    color: #0f172a; line-height: 1;
}
.project-contractor-wrap { display: flex; align-items: center; gap: 0.65rem; }
.contractor-icon {
    width: 38px; height: 38px;
    border-radius: 0.6rem;
    background: #f1f5f9;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.15rem; flex-shrink: 0;
}
.contractor-name { font-size: 0.85rem; color: #475569; font-weight: 500; }
.metric-chip {
    display: inline-flex; align-items: center; gap: 0.3rem;
    padding: 0.4rem 0.7rem; border-radius: 0.6rem;
    font-weight: 800; font-size: 0.9rem;
}
.metric-chip.green { background: rgba(16, 185, 129, 0.1); color: #059669; }
.metric-chip.amber { background: rgba(245, 158, 11, 0.1); color: #d97706; }
.metric-chip.red { background: rgba(239, 68, 68, 0.1); color: #dc2626; }

.project-headers {
    display: grid;
    grid-template-columns: 64px 1.4fr 1.7fr 1fr 1.3fr 90px 90px 130px;
    gap: 1.25rem;
    padding: 0.85rem 1.25rem;
    background: #2563eb;
    color: white;
    font-size: 0.72rem; font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}
.project-headers .center { text-align: center; }

/* ── Filter / Slicer panel ─────────────────────────────────────────── */
.filter-panel {
    background: white;
    border-radius: 1.25rem;
    padding: 1rem 1.5rem 0.5rem 1.5rem;
    margin-bottom: 1.25rem;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    border-left: 4px solid #3b82f6;
}
.filter-panel-title {
    font-family: 'Outfit', sans-serif;
    font-weight: 700; color: #0a1f5c;
    font-size: 0.95rem; margin-bottom: 0.5rem;
}

/* ── Chart containers - WHITE background, rounded borders ────────── */
.chart-container {
    background: white;
    border-radius: 1.25rem;
    padding: 1.5rem;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    margin-bottom: 1.25rem;
    border: 1px solid #f1f5f9;
}
.chart-title {
    font-family: 'Outfit', sans-serif;
    font-weight: 700; color: #0a1f5c;
    font-size: 1.1rem; margin: 0 0 0.75rem 0;
}

/* Make Plotly charts use white background */
.js-plotly-plot, .plot-container, .svg-container {
    background: white !important;
}
.js-plotly-plot .plotly .modebar {
    background: white !important;
}

/* ── Footer ────────────────────────────────────────────────────────── */
.footer-strip {
    background: white;
    border-radius: 1.25rem;
    padding: 1.15rem 1.75rem;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    display: flex; align-items: center; justify-content: space-between;
    flex-wrap: wrap; gap: 1rem;
    margin-top: 1.5rem;
}
.footer-trophy {
    width: 42px; height: 42px;
    border-radius: 50%;
    background: linear-gradient(135deg, #ef4444, #dc2626);
    color: white;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.2rem;
    box-shadow: 0 4px 10px rgba(239, 68, 68, 0.3);
}
.footer-commitment { font-weight: 800; color: #dc2626; font-size: 0.95rem; }
.footer-item {
    display: inline-flex; align-items: center; gap: 0.4rem;
    color: #64748b; font-size: 0.85rem; font-weight: 500;
}
.footer-dot {
    width: 9px; height: 9px;
    border-radius: 50%; display: inline-block;
}
.footer-time {
    background: linear-gradient(135deg, #10b981, #059669);
    color: white;
    padding: 0.4rem 1rem;
    border-radius: 9999px;
    font-weight: 800; font-size: 0.8rem;
    box-shadow: 0 4px 10px rgba(16, 185, 129, 0.3);
}

/* ── Buttons ──────────────────────────────────────────────────────── */
.stButton button {
    border-radius: 0.75rem !important;
    font-weight: 700 !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    transition: all 0.2s ease !important;
    border: none !important;
    box-shadow: 0 2px 6px rgba(0,0,0,0.08) !important;
}
.stButton button[kind="primary"] {
    background: linear-gradient(135deg, #2563eb, #1d4ed8) !important;
    box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3) !important;
}
.stButton button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 8px 20px rgba(0,0,0,0.12) !important;
}
.stDownloadButton button {
    background: linear-gradient(135deg, #10b981, #059669) !important;
    color: white !important;
    border-radius: 0.75rem !important;
    font-weight: 700 !important;
    box-shadow: 0 4px 12px rgba(16, 185, 129, 0.3) !important;
}

/* ── Form inputs ──────────────────────────────────────────────────── */
.stTextInput input, .stDateInput input, .stNumberInput input,
.stSelectbox > div > div, .stTextArea textarea, [data-baseweb="select"] > div {
    border-radius: 0.75rem !important;
    border-color: #e2e8f0 !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
}
[data-baseweb="tag"] {
    background: rgba(59, 130, 246, 0.1) !important;
    color: #2563eb !important;
}

/* ── Page title ─────────────────────────────────────────────────── */
.page-title {
    font-family: 'Outfit', sans-serif;
    font-weight: 800; font-size: 2.25rem;
    color: #0a1f5c; letter-spacing: -0.03em;
    margin-bottom: 0.25rem;
}
.page-subtitle { color: #64748b; font-size: 1rem; margin-bottom: 1.5rem; }

/* ── Sidebar quick-action buttons (Add Project / Weekly Update) ───── */
[data-testid="stSidebar"] [data-testid="column"]:nth-child(1) .stButton button {
    background: linear-gradient(135deg, #10b981, #059669) !important;
    color: white !important;
    border-radius: 0.75rem !important;
    padding: 0.85rem 0.5rem !important;
    font-weight: 700 !important;
    font-size: 0.85rem !important;
    line-height: 1.2 !important;
    border: none !important;
    box-shadow: 0 4px 12px rgba(16, 185, 129, 0.35) !important;
    white-space: pre-line !important;
}
[data-testid="stSidebar"] [data-testid="column"]:nth-child(2) .stButton button {
    background: linear-gradient(135deg, #3b82f6, #2563eb) !important;
    color: white !important;
    border-radius: 0.75rem !important;
    padding: 0.85rem 0.5rem !important;
    font-weight: 700 !important;
    font-size: 0.85rem !important;
    line-height: 1.2 !important;
    border: none !important;
    box-shadow: 0 4px 12px rgba(59, 130, 246, 0.35) !important;
    white-space: pre-line !important;
}
[data-testid="stSidebar"] .stButton button:hover {
    transform: translateY(-2px) !important;
    filter: brightness(1.1) !important;
}

/* ── REMOVE THE BROKEN PROGRESS BAR ARTIFACT ──────────────────────── */
/* Some Streamlit containers were rendering a thin progress-like bar artifact. */
[data-testid="stStatusWidget"], [data-testid="stProgressLabel"], 
div[style*="background: linear-gradient(90deg, rgb(0, 104, 201)"] {
    display: none !important;
}
</style>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# DATA LAYER (unchanged)
# ═══════════════════════════════════════════════════════════════════════════════
DATA_FILE = Path("gridco_data.xlsx")

SAMPLE_PROJECTS = [
    {"project_id": "GR-001", "name": "PWALUGU SOLRA PROJECT",
     "scope": "Design, supply, installation and commissioning of 50MW Solar PV Plant.",
     "category": "Solar", "region": "Northern", "project_manager": "Kwame Asante",
     "contractor": "SunPower Ghana Ltd.", "start_date": "2024-06-01", "end_date": "2026-08-31",
     "phase": "Construction", "status": "On Track", "progress": 85.0,
     "budget_ghs_m": 120.0, "spent_ghs_m": 102.0, "risks": 2, "delays": 1},
    {"project_id": "GR-002", "name": "YENDI SOLAR PROJECT",
     "scope": "Design, supply, installation and commissioning of 40MW Solar PV Plant.",
     "category": "Solar", "region": "Northern", "project_manager": "Esi Mensah",
     "contractor": "GreenTech Solutions Ltd.", "start_date": "2024-09-01", "end_date": "2026-12-31",
     "phase": "Construction", "status": "At Risk", "progress": 62.0,
     "budget_ghs_m": 95.0, "spent_ghs_m": 58.0, "risks": 3, "delays": 2},
    {"project_id": "GR-003", "name": "CENIT POWER PHASE 1",
     "scope": "Construction and commissioning of 200MW Combined Cycle Power Plant.",
     "category": "Thermal", "region": "Greater Accra", "project_manager": "Joseph Darko",
     "contractor": "MegaPower Engineering Ltd.", "start_date": "2024-01-15", "end_date": "2026-06-30",
     "phase": "Construction", "status": "Behind", "progress": 45.0,
     "budget_ghs_m": 380.0, "spent_ghs_m": 165.0, "risks": 4, "delays": 3},
    {"project_id": "GR-004", "name": "GRIDCO NEW HEAD OFFICE PROJECT",
     "scope": "Design and construction of new head office building and facilities.",
     "category": "Building", "region": "Greater Accra", "project_manager": "Abena Osei",
     "contractor": "BuildCo Ltd.", "start_date": "2024-03-01", "end_date": "2025-12-31",
     "phase": "Construction", "status": "On Track", "progress": 78.0,
     "budget_ghs_m": 45.0, "spent_ghs_m": 35.0, "risks": 1, "delays": 1},
    {"project_id": "GR-005", "name": "TEMA SUBSTATION UPGRADE",
     "scope": "330kV substation reinforcement with new transformers and switchgear.",
     "category": "Substation", "region": "Greater Accra", "project_manager": "Mavis Adu",
     "contractor": "SiemensGH", "start_date": "2024-04-01", "end_date": "2026-03-31",
     "phase": "Procurement", "status": "On Track", "progress": 55.0,
     "budget_ghs_m": 88.0, "spent_ghs_m": 48.0, "risks": 2, "delays": 1},
    {"project_id": "GR-006", "name": "KUMASI-OFFINSO 161KV LINE",
     "scope": "60km transmission line construction with tower erection and stringing.",
     "category": "Transmission", "region": "Ashanti", "project_manager": "Ibrahim Mahama",
     "contractor": "VoltTech", "start_date": "2024-05-15", "end_date": "2026-10-31",
     "phase": "Construction", "status": "At Risk", "progress": 38.0,
     "budget_ghs_m": 72.0, "spent_ghs_m": 28.0, "risks": 3, "delays": 2},
    {"project_id": "GR-007", "name": "SCADA UPGRADE PROGRAMME",
     "scope": "National SCADA modernisation with real-time grid monitoring.",
     "category": "SCADA", "region": "National", "project_manager": "Afia Boateng",
     "contractor": "ABB Ghana", "start_date": "2024-02-01", "end_date": "2025-12-31",
     "phase": "Testing", "status": "On Track", "progress": 90.0,
     "budget_ghs_m": 22.0, "spent_ghs_m": 20.0, "risks": 1, "delays": 0},
    {"project_id": "GR-008", "name": "WA GRID EXTENSION",
     "scope": "161kV transmission line to Wa with new substation.",
     "category": "Transmission", "region": "Upper West", "project_manager": "Kojo Acheampong",
     "contractor": "PowerBuild", "start_date": "2024-07-01", "end_date": "2027-03-31",
     "phase": "Design", "status": "Behind", "progress": 25.0,
     "budget_ghs_m": 145.0, "spent_ghs_m": 38.0, "risks": 5, "delays": 4},
]

SAMPLE_RISKS = [
    {"risk_id": "RK-001", "project_id": "GR-003", "title": "Combined Cycle Project",
     "category": "Schedule", "description": "Contractor variation order pending Board approval",
     "severity": "Critical", "owner": "Joseph Darko", "status": "Open"},
    {"risk_id": "RK-002", "project_id": "GR-008", "title": "Wa Grid Extension",
     "category": "Funding", "description": "GHS 12M funding shortfall - may stall Q3",
     "severity": "Critical", "owner": "Kojo Acheampong", "status": "Open"},
    {"risk_id": "RK-003", "project_id": "GR-002", "title": "Yendi Solar",
     "category": "Technical", "description": "Inverter delivery delay from supplier",
     "severity": "High", "owner": "Esi Mensah", "status": "Open"},
    {"risk_id": "RK-004", "project_id": "GR-006", "title": "Kumasi-Offinso Line",
     "category": "Regulatory", "description": "ROW permits delayed in 2 districts",
     "severity": "High", "owner": "Ibrahim Mahama", "status": "Open"},
    {"risk_id": "RK-005", "project_id": "GR-008", "title": "Wa Grid Extension",
     "category": "Resource", "description": "Skilled labor shortage for remote location",
     "severity": "Medium", "owner": "Kojo Acheampong", "status": "Open"},
    {"risk_id": "RK-006", "project_id": "GR-001", "title": "Pwalugu Solra",
     "category": "Weather", "description": "Rainy season may impact final commissioning",
     "severity": "Low", "owner": "Kwame Asante", "status": "Watch"},
    {"risk_id": "RK-007", "project_id": "GR-004", "title": "Head Office",
     "category": "Quality", "description": "Final inspections pending; punch list items",
     "severity": "Low", "owner": "Abena Osei", "status": "Watch"},
]

SAMPLE_DELAYS = [
    {"delay_id": "DL-001", "project_id": "GR-003", "project_name": "CENIT Power",
     "description": "Schedule slippage on civil works - 3 months behind",
     "days_delay": 90, "owner": "Joseph Darko", "priority": "URGENT",
     "target_date": "2026-04-30", "status": "In Progress"},
    {"delay_id": "DL-002", "project_id": "GR-002", "project_name": "Yendi Solar",
     "description": "Inverter delivery delay impacting commissioning",
     "days_delay": 45, "owner": "Esi Mensah", "priority": "HIGH",
     "target_date": "2026-05-15", "status": "In Progress"},
    {"delay_id": "DL-003", "project_id": "GR-006", "project_name": "Kumasi-Offinso",
     "description": "ROW permit delays in 2 districts",
     "days_delay": 30, "owner": "Ibrahim Mahama", "priority": "HIGH",
     "target_date": "2026-05-10", "status": "Pending"},
    {"delay_id": "DL-004", "project_id": "GR-008", "project_name": "Wa Grid Extension",
     "description": "Funding shortfall causing procurement delays",
     "days_delay": 60, "owner": "Kojo Acheampong", "priority": "URGENT",
     "target_date": "2026-04-25", "status": "Pending"},
]


def load_data():
    if DATA_FILE.exists():
        try:
            projects = pd.read_excel(DATA_FILE, sheet_name="projects")
            risks = pd.read_excel(DATA_FILE, sheet_name="risks")
            delays = pd.read_excel(DATA_FILE, sheet_name="delays")
            try:
                updates = pd.read_excel(DATA_FILE, sheet_name="weekly_updates")
            except (ValueError, KeyError):
                updates = pd.DataFrame(columns=["project_id", "week_ending", "progress",
                                                  "status", "phase", "key_progress",
                                                  "issues", "reported_by"])
            return projects, risks, delays, updates
        except Exception:
            pass
    projects = pd.DataFrame(SAMPLE_PROJECTS)
    risks = pd.DataFrame(SAMPLE_RISKS)
    delays = pd.DataFrame(SAMPLE_DELAYS)
    updates = pd.DataFrame(columns=["project_id", "week_ending", "progress", "status",
                                      "phase", "key_progress", "issues", "reported_by"])
    return projects, risks, delays, updates


def save_data(projects, risks, delays, updates):
    with pd.ExcelWriter(DATA_FILE, engine="openpyxl") as writer:
        projects.to_excel(writer, sheet_name="projects", index=False)
        risks.to_excel(writer, sheet_name="risks", index=False)
        delays.to_excel(writer, sheet_name="delays", index=False)
        updates.to_excel(writer, sheet_name="weekly_updates", index=False)
    for key in ("projects", "risks", "delays", "updates"):
        if key in st.session_state:
            del st.session_state[key]


def get_data():
    if "projects" not in st.session_state:
        p, r, d, u = load_data()
        st.session_state.projects = p
        st.session_state.risks = r
        st.session_state.delays = d
        st.session_state.updates = u
    return (st.session_state.projects, st.session_state.risks,
            st.session_state.delays, st.session_state.updates)


# ═══════════════════════════════════════════════════════════════════════════════
# CONSTANTS
# ═══════════════════════════════════════════════════════════════════════════════
CATEGORIES = ["Solar", "Thermal", "Hydro", "Transmission", "Substation",
              "SCADA", "Building", "Smart Grid", "Other"]
REGIONS = ["Greater Accra", "Ashanti", "Western", "Central", "Eastern", "Volta",
           "Northern", "Bono", "Bono East", "Western North", "Upper West",
           "Upper East", "Savannah", "Oti", "Ahafo", "North East", "National"]
STATUSES = ["Planning", "On Track", "At Risk", "Behind", "Completed", "Suspended"]
PHASES = ["Planning", "Design", "Procurement", "Construction", "Testing",
          "Commissioning", "Closed"]

CAT_ICON = {"Solar": "☀️", "Thermal": "⚡", "Hydro": "💧", "Transmission": "📡",
            "Substation": "🔌", "SCADA": "💻", "Building": "🏢",
            "Smart Grid": "🌐", "Other": "📦"}
CAT_BADGE = {"Solar": "badge-solar", "Thermal": "badge-thermal", "Hydro": "badge-solar",
             "Transmission": "badge-transmission", "Substation": "badge-substation",
             "Building": "badge-building", "SCADA": "badge-scada",
             "Smart Grid": "badge-scada", "Other": "badge-other"}
CAT_BOX = {"Solar": "solar", "Thermal": "thermal", "Hydro": "solar",
           "Transmission": "transmission", "Substation": "substation",
           "Building": "building", "SCADA": "scada",
           "Smart Grid": "scada", "Other": "other"}
STATUS_PILL = {"On Track": "pill-ontrack", "At Risk": "pill-atrisk",
               "Behind": "pill-behind", "Completed": "pill-complete",
               "Planning": "pill-planning", "Suspended": "pill-behind"}
STATUS_ICON = {"On Track": "✓", "At Risk": "⚠", "Behind": "↓",
               "Completed": "✓", "Planning": "○", "Suspended": "⏸"}
STATUS_COLOR = {"On Track": "#10b981", "At Risk": "#f59e0b", "Behind": "#ef4444",
                "Completed": "#3b82f6", "Planning": "#8b5cf6", "Suspended": "#64748b"}


def progress_color(pct):
    if pct >= 80: return "green"
    if pct >= 60: return "blue"
    if pct >= 40: return "purple"
    if pct >= 20: return "orange"
    return "red"


def next_project_id(projects_df):
    if len(projects_df) == 0: return "GR-001"
    existing = projects_df["project_id"].dropna().tolist()
    nums = []
    for pid in existing:
        try: nums.append(int(str(pid).split("-")[-1]))
        except ValueError: continue
    next_num = (max(nums) + 1) if nums else 1
    return f"GR-{next_num:03d}"


def style_plotly_chart(fig, height=350):
    """Apply consistent white-background styling to all charts."""
    fig.update_layout(
        height=height,
        margin=dict(t=20, b=40, l=40, r=20),
        font=dict(family="Plus Jakarta Sans", size=12, color="#1e293b"),
        paper_bgcolor="white",
        plot_bgcolor="white",
        xaxis=dict(
            gridcolor="#f1f5f9",
            zerolinecolor="#e2e8f0",
            tickfont=dict(color="#475569", size=11),
            title_font=dict(color="#1e293b", size=12),
        ),
        yaxis=dict(
            gridcolor="#f1f5f9",
            zerolinecolor="#e2e8f0",
            tickfont=dict(color="#475569", size=11),
            title_font=dict(color="#1e293b", size=12),
        ),
        legend=dict(font=dict(color="#1e293b", size=11)),
    )
    return fig


# ═══════════════════════════════════════════════════════════════════════════════
# UI COMPONENTS
# ═══════════════════════════════════════════════════════════════════════════════

def render_director_header():
    """Title bar with REAL director photo and Ghana flag rays."""
    if DIRECTOR_B64:
        avatar_img = f'<img src="data:image/png;base64,{DIRECTOR_B64}" class="director-avatar-img" alt="Director" />'
    else:
        # Fallback if photo not found
        avatar_img = '<div class="director-avatar-img" style="background: linear-gradient(135deg, #475569, #1e293b);"></div>'

    st.markdown(f"""
    <div class="director-card">
        <div class="director-content">
            <div class="director-left">
                <div class="director-title-text">PROJECT DASHBOARD</div>
                <div class="director-subtitle-text">Real-time Overview of All Projects</div>
            </div>
            <div class="director-right">
                <div class="director-meta">
                    <div class="director-role-label">DIRECTOR OF PROJECTS</div>
                    <div class="director-name-text">Ing. Benjamin Kingsford Ntsin</div>
                    <div class="director-quote-text">"Delivering Excellence, Building the Future"</div>
                </div>
                {avatar_img}
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def kpi_card_html(icon, color, title, value, subtitle):
    return f"""
    <div class="kpi-card">
        <div class="kpi-row">
            <div class="kpi-icon {color}">{icon}</div>
            <div class="kpi-text">
                <div class="kpi-title {color}">{title}</div>
                <div class="kpi-value">{value}</div>
                <div class="kpi-subtitle">{subtitle}</div>
            </div>
        </div>
    </div>
    """


def render_kpi_grid(projects):
    total = len(projects)
    avg = int(projects["progress"].mean()) if total else 0
    risks = int(projects["risks"].sum()) if total else 0
    delays = int(projects["delays"].sum()) if total else 0
    ontrack = int((projects["status"] == "On Track").sum()) if total else 0

    cols = st.columns(5, gap="medium")
    kpis = [
        ("📁", "blue", "TOTAL PROJECTS", total, "All Projects"),
        ("📈", "green", "AVERAGE PROGRESS", f"{avg}%", "Across All Projects"),
        ("⚠️", "orange", "ACTIVE RISKS", risks, "Require Attention"),
        ("🕐", "red", "ACTIVE DELAYS", delays, "Behind Schedule"),
        ("✅", "purple", "ON TRACK", ontrack, "Projects On Track"),
    ]
    for col, k in zip(cols, kpis):
        with col:
            st.markdown(kpi_card_html(*k), unsafe_allow_html=True)


def render_project_list(projects):
    """CRITICAL FIX: build ONE complete HTML string (no \\n between blocks).

    Streamlit's markdown parser interprets blank lines between consecutive
    block-level elements as paragraph breaks, which can cause raw HTML to
    leak through. Joining everything into a single contiguous string keeps
    Streamlit from re-parsing.
    """
    if len(projects) == 0:
        st.info("No projects match the current filters. Adjust filters above or create new projects.")
        return

    # Build entire table as ONE string, no newlines between HTML tags
    html_parts = []

    # Headers
    html_parts.append('<div class="project-headers">')
    html_parts.append('<div>#</div><div>Project Name</div><div>Scope</div>')
    html_parts.append('<div>Progress</div><div>Contractor</div>')
    html_parts.append('<div class="center">Risks</div><div class="center">Delays</div>')
    html_parts.append('<div class="center">Status</div>')
    html_parts.append('</div>')

    # Container
    html_parts.append('<div class="project-rows-container">')

    for idx, (_, p) in enumerate(projects.iterrows()):
        cat = p.get("category", "Other")
        pct = float(p.get("progress", 0))
        status = p.get("status", "Planning")
        risks_n = int(p.get("risks", 0))
        delays_n = int(p.get("delays", 0))
        risk_cls = "red" if risks_n >= 4 else "amber" if risks_n >= 2 else "green"
        delay_cls = "red" if delays_n >= 3 else "amber" if delays_n >= 1 else "green"

        row = (
            f'<div class="project-row">'
            f'<div><div class="project-num-badge {CAT_BADGE.get(cat, "badge-other")}">{idx + 1}</div></div>'
            f'<div class="project-name-wrap">'
            f'<div class="project-icon-box {CAT_BOX.get(cat, "other")}">{CAT_ICON.get(cat, "📦")}</div>'
            f'<div>'
            f'<div class="project-name-text">{p.get("name", "—")}</div>'
            f'<div class="project-id-text">{p.get("project_id", "")}</div>'
            f'</div>'
            f'</div>'
            f'<div class="project-scope-text">{p.get("scope", "")}</div>'
            f'<div>'
            f'<div class="project-progress-pct">{int(pct)}%</div>'
            f'<div class="progress-bar">'
            f'<div class="progress-fill {progress_color(pct)}" style="width: {pct}%;"></div>'
            f'</div>'
            f'</div>'
            f'<div class="project-contractor-wrap">'
            f'<div class="contractor-icon">🏢</div>'
            f'<div class="contractor-name">{p.get("contractor", "—")}</div>'
            f'</div>'
            f'<div style="text-align: center;">'
            f'<span class="metric-chip {risk_cls}">⚠ {risks_n}</span>'
            f'</div>'
            f'<div style="text-align: center;">'
            f'<span class="metric-chip {delay_cls}">🕐 {delays_n}</span>'
            f'</div>'
            f'<div style="text-align: center;">'
            f'<span class="status-pill {STATUS_PILL.get(status, "pill-planning")}">'
            f'{STATUS_ICON.get(status, "•")} {status.upper()}'
            f'</span>'
            f'</div>'
            f'</div>'
        )
        html_parts.append(row)

    html_parts.append('</div>')

    # Single contiguous render — no \n between parts
    st.markdown("".join(html_parts), unsafe_allow_html=True)


def render_dashboard_charts(projects):
    """Charts with white backgrounds and rounded borders."""
    if len(projects) == 0:
        return

    c1, c2 = st.columns(2, gap="medium")

    # Chart 1: Status donut
    with c1:
        with st.container():
            st.markdown('<div class="chart-container"><div class="chart-title">📊 Project Status Distribution</div></div>',
                        unsafe_allow_html=True)
            sc = projects["status"].value_counts().reset_index()
            sc.columns = ["Status", "Count"]
            fig = px.pie(sc, values="Count", names="Status", hole=0.55,
                         color="Status", color_discrete_map=STATUS_COLOR)
            fig.update_traces(textposition="inside", textinfo="percent",
                              marker=dict(line=dict(color="white", width=2)),
                              textfont=dict(color="white", size=14, family="Outfit"))
            fig = style_plotly_chart(fig, height=300)
            st.plotly_chart(fig, use_container_width=True)

    # Chart 2: Region count
    with c2:
        with st.container():
            st.markdown('<div class="chart-container"><div class="chart-title">🌍 Projects by Region</div></div>',
                        unsafe_allow_html=True)
            rc = projects["region"].value_counts().reset_index()
            rc.columns = ["Region", "Count"]
            fig = px.bar(rc, x="Count", y="Region", orientation="h",
                         color="Count",
                         color_continuous_scale=[[0, "#dbeafe"], [0.5, "#60a5fa"], [1, "#1e40af"]])
            fig.update_layout(yaxis={"categoryorder": "total ascending"},
                              coloraxis_showscale=False, showlegend=False)
            fig = style_plotly_chart(fig, height=300)
            st.plotly_chart(fig, use_container_width=True)

    # Chart 3: Progress per project (full width)
    with st.container():
        st.markdown('<div class="chart-container"><div class="chart-title">📈 Progress by Project</div></div>',
                    unsafe_allow_html=True)
        pdf = projects[["name", "progress", "status"]].sort_values("progress")
        fig = px.bar(pdf, x="progress", y="name", orientation="h", color="status",
                     color_discrete_map=STATUS_COLOR,
                     labels={"progress": "% Progress", "name": ""},
                     text=pdf["progress"].apply(lambda x: f"{int(x)}%"))
        fig.update_traces(textposition="inside", textfont_color="white",
                          textfont_size=12, textfont_family="Outfit")
        fig.update_layout(xaxis_range=[0, 100])
        fig = style_plotly_chart(fig, height=max(280, 45 * len(projects)))
        st.plotly_chart(fig, use_container_width=True)

    # Chart 4: Budget vs Spent
    with st.container():
        st.markdown('<div class="chart-container"><div class="chart-title">💰 Budget vs Spent (GHS Millions)</div></div>',
                    unsafe_allow_html=True)
        bdf = projects[["name", "budget_ghs_m", "spent_ghs_m"]].copy()
        bdf["remaining"] = (bdf["budget_ghs_m"] - bdf["spent_ghs_m"]).clip(lower=0)
        fig = go.Figure()
        fig.add_trace(go.Bar(name="Spent", x=bdf["name"], y=bdf["spent_ghs_m"],
                             marker_color="#3b82f6",
                             text=bdf["spent_ghs_m"].apply(lambda x: f"GHS {x:.0f}M"),
                             textposition="inside",
                             textfont=dict(color="white")))
        fig.add_trace(go.Bar(name="Remaining Budget", x=bdf["name"], y=bdf["remaining"],
                             marker_color="#cbd5e1",
                             text=bdf["remaining"].apply(lambda x: f"GHS {x:.0f}M"),
                             textposition="inside",
                             textfont=dict(color="#1e293b")))
        fig.update_layout(barmode="stack",
                          legend=dict(orientation="h", y=-0.15))
        fig = style_plotly_chart(fig, height=380)
        st.plotly_chart(fig, use_container_width=True)


def render_footer():
    today = datetime.now().strftime("%B %d, %Y")
    now = datetime.now().strftime("%I:%M %p").lstrip("0")
    st.markdown(f"""
    <div class="footer-strip">
        <div style="display: flex; align-items: center; gap: 1rem; flex-wrap: wrap;">
            <div class="footer-trophy">🏆</div>
            <span class="footer-commitment">Our Commitment:</span>
            <span class="footer-item"><span class="footer-dot" style="background: #facc15;"></span> Quality</span>
            <span class="footer-item"><span class="footer-dot" style="background: #f97316;"></span> Integrity</span>
            <span class="footer-item"><span class="footer-dot" style="background: #3b82f6;"></span> Timely Delivery</span>
            <span class="footer-item"><span class="footer-dot" style="background: #ef4444;"></span> Stakeholder Satisfaction</span>
        </div>
        <div style="display: flex; align-items: center; gap: 0.85rem;">
            <span style="color: #64748b; font-size: 0.85rem;"><strong style="color: #0f172a;">Last Updated:</strong> {today}</span>
            <span class="footer-time">🕐 {now}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# PAGES
# ═══════════════════════════════════════════════════════════════════════════════

def page_dashboard(projects, risks, delays, updates):
    render_director_header()

    # Slicers
    st.markdown('<div class="filter-panel"><div class="filter-panel-title">🎚️ Slicers — filter the whole dashboard</div></div>',
                unsafe_allow_html=True)
    fc1, fc2, fc3, fc4, fc5 = st.columns(5)
    with fc1:
        f_region = st.multiselect("Region", sorted(projects["region"].unique()),
                                  key="sl_region", placeholder="All regions")
    with fc2:
        f_status = st.multiselect("Status", sorted(projects["status"].unique()),
                                  key="sl_status", placeholder="All statuses")
    with fc3:
        f_contractor = st.multiselect("Contractor",
                                      sorted(projects["contractor"].unique()),
                                      key="sl_contractor", placeholder="All contractors")
    with fc4:
        f_category = st.multiselect("Category", sorted(projects["category"].unique()),
                                    key="sl_category", placeholder="All categories")
    with fc5:
        f_phase = st.multiselect("Phase", sorted(projects["phase"].unique()),
                                 key="sl_phase", placeholder="All phases")

    f = projects.copy()
    if f_region:     f = f[f["region"].isin(f_region)]
    if f_status:     f = f[f["status"].isin(f_status)]
    if f_contractor: f = f[f["contractor"].isin(f_contractor)]
    if f_category:   f = f[f["category"].isin(f_category)]
    if f_phase:      f = f[f["phase"].isin(f_phase)]

    if len(f) < len(projects):
        st.caption(f"📊 Showing **{len(f)} of {len(projects)}** projects (filters active)")

    render_kpi_grid(f)
    st.markdown('<div style="height: 1rem;"></div>', unsafe_allow_html=True)

    h1, h2 = st.columns([3, 1])
    with h1:
        st.markdown(
            '<div class="section-header-bar"><div class="section-header-title">'
            '📋 PROJECT LIST</div></div>',
            unsafe_allow_html=True,
        )
    with h2:
        csv = f.to_csv(index=False)
        st.download_button(
            "⬇️ Export CSV", csv,
            file_name=f"gridco_projects_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv", use_container_width=True,
        )
    render_project_list(f)

    st.markdown('<h2 style="color: #0a1f5c; font-family: Outfit; margin: 1.5rem 0 1rem 0;">📊 Live Analytics</h2>',
                unsafe_allow_html=True)
    render_dashboard_charts(f)

    render_footer()


def page_project_manager(projects, risks, delays, updates):
    st.markdown('<div class="page-title">📝 Project Manager</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Create a new project or update an existing one. Changes appear on the Dashboard immediately.</div>',
                unsafe_allow_html=True)

    mode = st.radio("Mode", ["➕ New Project", "✏️ Update Existing"],
                    horizontal=True, label_visibility="collapsed")
    is_new = mode.startswith("➕")

    selected_idx = None
    selected_pid = None
    if not is_new:
        opts = projects["project_id"] + " — " + projects["name"]
        choice = st.selectbox("Select project to update", opts.tolist())
        if choice:
            selected_pid = choice.split(" — ")[0]
            selected_idx = projects.index[projects["project_id"] == selected_pid][0]

    defaults = {"project_id": next_project_id(projects) if is_new else "",
                "name": "", "scope": "", "category": "Solar",
                "region": "Greater Accra", "project_manager": "", "contractor": "",
                "start_date": date.today(), "end_date": date(date.today().year + 1, 12, 31),
                "phase": "Planning", "status": "Planning", "progress": 0.0,
                "budget_ghs_m": 0.0, "spent_ghs_m": 0.0, "risks": 0, "delays": 0}
    if not is_new and selected_idx is not None:
        row = projects.loc[selected_idx]
        for k in defaults:
            v = row.get(k)
            if pd.notna(v):
                if k in ("start_date", "end_date") and isinstance(v, str):
                    try: defaults[k] = datetime.strptime(v[:10], "%Y-%m-%d").date()
                    except Exception: pass
                else: defaults[k] = v

    with st.form("proj_form", clear_on_submit=False):
        c1, c2 = st.columns(2, gap="large")
        with c1:
            pid = st.text_input("Project ID *", defaults["project_id"],
                                disabled=not is_new,
                                help="Auto-generated for new projects" if is_new else "Locked when updating")
            name = st.text_input("Project Name *", defaults["name"],
                                 placeholder="e.g. NEW SUBSTATION PROJECT")
            cat = st.selectbox("Category", CATEGORIES,
                               index=CATEGORIES.index(defaults["category"])
                               if defaults["category"] in CATEGORIES else 0)
            reg = st.selectbox("Region *", REGIONS,
                               index=REGIONS.index(defaults["region"])
                               if defaults["region"] in REGIONS else 0)
            pm = st.text_input("Project Manager", defaults["project_manager"])
            con = st.text_input("Contractor", defaults["contractor"])
            sd = st.date_input("Start Date", defaults["start_date"])
            ed = st.date_input("Planned End Date", defaults["end_date"])
        with c2:
            ph = st.selectbox("Current Phase", PHASES,
                              index=PHASES.index(defaults["phase"])
                              if defaults["phase"] in PHASES else 0)
            stat = st.selectbox("Status", STATUSES,
                                index=STATUSES.index(defaults["status"])
                                if defaults["status"] in STATUSES else 0)
            prog = st.slider("% Progress", 0.0, 100.0,
                             float(defaults["progress"]), step=1.0)
            bud = st.number_input("Budget (GHS M)", 0.0,
                                  value=float(defaults["budget_ghs_m"]), step=1.0)
            sp = st.number_input("Spent (GHS M)", 0.0,
                                 value=float(defaults["spent_ghs_m"]), step=1.0)
            rk = st.number_input("Active Risks", 0,
                                 value=int(defaults["risks"]), step=1)
            dl = st.number_input("Active Delays", 0,
                                 value=int(defaults["delays"]), step=1)
            sc = st.text_area("Scope / Description", defaults["scope"], height=100,
                              placeholder="Brief description of project scope...")

        submitted = st.form_submit_button(
            "✅ Save Changes" if not is_new else "➕ Create Project",
            type="primary", use_container_width=True,
        )

        if submitted:
            if not pid or not name:
                st.error("Project ID and Name are required.")
            else:
                new_row = {"project_id": pid, "name": name, "scope": sc,
                           "category": cat, "region": reg, "project_manager": pm,
                           "contractor": con, "start_date": str(sd), "end_date": str(ed),
                           "phase": ph, "status": stat, "progress": prog,
                           "budget_ghs_m": bud, "spent_ghs_m": sp,
                           "risks": rk, "delays": dl}
                if is_new:
                    if pid in projects["project_id"].values:
                        st.error(f"Project ID '{pid}' already exists. Use Update mode instead.")
                    else:
                        projects = pd.concat([projects, pd.DataFrame([new_row])],
                                             ignore_index=True)
                        save_data(projects, risks, delays, updates)
                        st.success(f"✅ Project **{pid}** created and added to dashboard!")
                        st.balloons()
                        st.rerun()
                else:
                    for k, v in new_row.items():
                        projects.loc[selected_idx, k] = v
                    save_data(projects, risks, delays, updates)
                    st.success(f"✅ Project **{pid}** updated! Dashboard refreshing...")
                    st.rerun()

    if not is_new and selected_pid:
        with st.expander("⚠️ Danger Zone — Delete Project"):
            st.warning(f"Permanently delete **{selected_pid}**? This cannot be undone.")
            if st.button("🗑️ Delete Project", type="secondary"):
                projects = projects[projects["project_id"] != selected_pid].reset_index(drop=True)
                save_data(projects, risks, delays, updates)
                st.success(f"Project {selected_pid} deleted.")
                st.rerun()


def page_weekly_updates(projects, risks, delays, updates):
    st.markdown('<div class="page-title">📅 Weekly Progress Input</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Log weekly progress per project. The dashboard updates automatically when you submit.</div>',
                unsafe_allow_html=True)

    st.markdown("### 📊 Current Snapshot")
    snap_cols = st.columns(3)
    snap_cols[0].metric("Total Projects", len(projects))
    snap_cols[1].metric("Weekly Updates Logged", len(updates))
    snap_cols[2].metric("Avg Portfolio Progress",
                         f"{int(projects['progress'].mean())}%")

    st.markdown("---")
    st.markdown("### ✏️ Submit a Weekly Update")

    with st.form("weekly_form", clear_on_submit=True):
        c1, c2 = st.columns(2, gap="large")
        with c1:
            opts = projects["project_id"] + " — " + projects["name"]
            pick = st.selectbox("Project *", opts.tolist())
            pid = pick.split(" — ")[0]
            wk = st.date_input("Week Ending", date.today())

            current_row = projects[projects["project_id"] == pid].iloc[0]
            cur_prog = float(current_row["progress"])
            cur_status = current_row["status"]
            cur_phase = current_row["phase"]

            st.caption(f"📌 Current: **{int(cur_prog)}%** · Status: **{cur_status}** · Phase: **{cur_phase}**")

            new_p = st.slider("Updated % Progress", 0.0, 100.0, cur_prog, step=1.0)
            ns = st.selectbox("Updated Status", STATUSES,
                              index=STATUSES.index(cur_status) if cur_status in STATUSES else 1)
            nph = st.selectbox("Updated Phase", PHASES,
                               index=PHASES.index(cur_phase) if cur_phase in PHASES else 0)
        with c2:
            by = st.text_input("Reported By", placeholder="Your name")
            kp = st.text_area("Key Progress This Week", height=100,
                              placeholder="What was achieved this week?")
            iss = st.text_area("Issues / Blockers", height=100,
                               placeholder="Any blockers or concerns?")

        submitted = st.form_submit_button("💾 Save Weekly Update → Update Dashboard",
                                           type="primary", use_container_width=True)

        if submitted:
            new_update = pd.DataFrame([{
                "project_id": pid, "week_ending": str(wk),
                "progress": new_p, "status": ns, "phase": nph,
                "key_progress": kp, "issues": iss, "reported_by": by,
            }])
            updates = pd.concat([updates, new_update], ignore_index=True)
            projects.loc[projects["project_id"] == pid, "progress"] = new_p
            projects.loc[projects["project_id"] == pid, "status"] = ns
            projects.loc[projects["project_id"] == pid, "phase"] = nph
            save_data(projects, risks, delays, updates)
            st.success(f"✅ Weekly update saved for **{pid}**. Dashboard now shows {int(new_p)}% progress.")
            st.rerun()

    st.markdown("---")
    st.markdown("### 📜 Recent Updates History")
    if len(updates) == 0:
        st.info("No weekly updates logged yet. Submit the first one above.")
    else:
        history = updates.sort_values("week_ending", ascending=False).head(20).copy()
        st.dataframe(history, use_container_width=True, hide_index=True,
                     column_config={
                         "project_id": "Project",
                         "week_ending": st.column_config.TextColumn("Week Ending"),
                         "progress": st.column_config.ProgressColumn("Progress",
                                                                       min_value=0, max_value=100,
                                                                       format="%.0f%%"),
                     })

    if len(updates) > 1:
        st.markdown("---")
        st.markdown("### 📈 Progress Trends")
        u = updates.copy()
        u["week_ending"] = pd.to_datetime(u["week_ending"])
        u = u.sort_values("week_ending")
        fig = px.line(u, x="week_ending", y="progress", color="project_id",
                      markers=True, labels={"week_ending": "Week", "progress": "% Progress"})
        fig.update_layout(yaxis_range=[0, 100])
        fig = style_plotly_chart(fig, height=380)
        st.plotly_chart(fig, use_container_width=True)


def page_risks(risks, projects):
    st.markdown('<div class="page-title">⚠️ Risk Register</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="page-subtitle"><strong>{len(risks)}</strong> active risks across the portfolio</div>',
                unsafe_allow_html=True)

    sev_filter = st.multiselect("Filter by severity",
                                ["Critical", "High", "Medium", "Low"],
                                placeholder="All severities")
    f = risks if not sev_filter else risks[risks["severity"].isin(sev_filter)]

    sev_colors = {"Critical": "#ef4444", "High": "#f97316",
                  "Medium": "#f59e0b", "Low": "#10b981"}

    # Build single HTML string
    parts = []
    for _, r in f.iterrows():
        sev = r.get("severity", "Medium")
        sc = sev_colors.get(sev, "#64748b")
        parts.append(
            f'<div class="project-row" style="grid-template-columns: 100px 1fr 120px 130px;">'
            f'<div style="font-weight: 800; color: #2563eb; font-family: Outfit;">{r.get("risk_id", "")}</div>'
            f'<div>'
            f'<div style="font-weight: 700; color: #0f172a; font-family: Outfit; font-size: 1.05rem;">{r.get("title", "")}</div>'
            f'<div style="font-size: 0.85rem; color: #64748b; margin-top: 0.3rem;">{r.get("description", "")}</div>'
            f'<div style="font-size: 0.75rem; color: #94a3b8; margin-top: 0.4rem;">'
            f'👤 {r.get("owner", "—")} · 🏷️ {r.get("category", "—")}'
            f'</div>'
            f'</div>'
            f'<div style="text-align: center;">'
            f'<div style="background: {sc}; color: white; padding: 0.4rem 0.95rem;'
            f'border-radius: 9999px; font-weight: 800; font-size: 0.75rem;'
            f'letter-spacing: 0.05em; display: inline-block; text-transform: uppercase;">'
            f'{sev}</div>'
            f'</div>'
            f'<div style="text-align: center;">'
            f'<span class="status-pill pill-planning">{r.get("status", "Open")}</span>'
            f'</div>'
            f'</div>'
        )
    st.markdown(f'<div class="project-rows-container">{"".join(parts)}</div>', unsafe_allow_html=True)


def page_delays(delays):
    st.markdown('<div class="page-title">🕐 Delays & Actions</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="page-subtitle"><strong>{len(delays)}</strong> active delays requiring attention</div>',
                unsafe_allow_html=True)

    pri_colors = {"URGENT": "#ef4444", "HIGH": "#f97316",
                  "MEDIUM": "#f59e0b", "LOW": "#10b981"}

    parts = []
    for _, d in delays.iterrows():
        pri = d.get("priority", "MEDIUM")
        pc = pri_colors.get(pri, "#64748b")
        parts.append(
            f'<div class="project-row" style="grid-template-columns: 100px 1fr 90px 120px 120px;">'
            f'<div style="font-weight: 800; color: #2563eb; font-family: Outfit;">{d.get("delay_id", "")}</div>'
            f'<div>'
            f'<div style="font-weight: 700; color: #0f172a; font-family: Outfit; font-size: 1.05rem;">{d.get("project_name", "")}</div>'
            f'<div style="font-size: 0.85rem; color: #64748b; margin-top: 0.3rem;">{d.get("description", "")}</div>'
            f'<div style="font-size: 0.75rem; color: #94a3b8; margin-top: 0.4rem;">👤 {d.get("owner", "—")}</div>'
            f'</div>'
            f'<div style="text-align: center;">'
            f'<div style="font-family: Outfit; font-weight: 800; font-size: 1.6rem; color: #ef4444;">{int(d.get("days_delay", 0))}</div>'
            f'<div style="font-size: 0.7rem; color: #94a3b8; font-weight: 600;">DAYS</div>'
            f'</div>'
            f'<div style="text-align: center;">'
            f'<div style="background: {pc}; color: white; padding: 0.4rem 0.95rem;'
            f'border-radius: 9999px; font-weight: 800; font-size: 0.75rem;'
            f'letter-spacing: 0.05em; display: inline-block;">{pri}</div>'
            f'</div>'
            f'<div style="text-align: center; font-size: 0.85rem; color: #64748b; font-weight: 500;">'
            f'{d.get("target_date", "—")}'
            f'</div>'
            f'</div>'
        )
    st.markdown(f'<div class="project-rows-container">{"".join(parts)}</div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════════
def main():
    projects, risks, delays, updates = get_data()

    # Handle page override from quick-action buttons
    page_override = st.session_state.get("page_override", None)

    with st.sidebar:
        # Real GRIDCo logo (white text version)
        if LOGO_B64:
            logo_html = f'<img src="data:image/png;base64,{LOGO_B64}" style="max-width: 200px;" alt="GRIDCo" />'
        else:
            logo_html = '''
            <div style="display: inline-flex; align-items: center; gap: 0.85rem;">
                <div style="width: 54px; height: 54px; border-radius: 50%;
                            background: conic-gradient(from 0deg, #006b3f 0deg 120deg, #fed100 120deg 240deg, #ce1126 240deg 360deg);
                            display: flex; align-items: center; justify-content: center;">
                    <div style="width: 44px; height: 44px; border-radius: 50%; background: #fed100;
                                display: flex; align-items: center; justify-content: center;">
                        <span style="color: black; font-size: 1.5rem;">★</span>
                    </div>
                </div>
                <div style="text-align: left;">
                    <div style="font-family: Outfit; font-size: 1.6rem; font-weight: 900; color: white;">GRIDCo</div>
                    <div style="font-size: 0.62rem; color: rgba(255,255,255,0.6);">Backbone to Power Delivery</div>
                </div>
            </div>
            '''

        st.markdown(f"""
        <div style="text-align: center; padding: 1.5rem 1rem 1.25rem 1rem;
                    border-bottom: 1px solid rgba(255,255,255,0.08); margin-bottom: 0.5rem;">
            {logo_html}
        </div>
        """, unsafe_allow_html=True)

        # ── QUICK ACTIONS — prominent buttons at the top ──────────────────────
        st.markdown("""
        <div style="padding: 0.5rem 0.75rem 0.25rem 0.75rem;">
            <div style="font-size: 0.7rem; color: rgba(255,255,255,0.5);
                        text-transform: uppercase; letter-spacing: 0.1em;
                        font-weight: 700; margin-bottom: 0.5rem;">
                ⚡ Quick Actions
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Quick action buttons - these jump straight to the relevant form
        qa_col1, qa_col2 = st.columns(2, gap="small")
        with qa_col1:
            if st.button("➕ New\nProject", use_container_width=True, key="qa_new",
                         help="Create a new project"):
                st.session_state.page_override = "new_project"
                st.rerun()
        with qa_col2:
            if st.button("📅 Weekly\nUpdate", use_container_width=True, key="qa_weekly",
                         help="Log weekly progress"):
                st.session_state.page_override = "weekly_update"
                st.rerun()

        st.markdown('<div style="height: 1rem;"></div>', unsafe_allow_html=True)

        # ── NAVIGATION MENU ────────────────────────────────────────────────────
        st.markdown("""
        <div style="padding: 0 0.75rem 0.25rem 0.75rem;">
            <div style="font-size: 0.7rem; color: rgba(255,255,255,0.5);
                        text-transform: uppercase; letter-spacing: 0.1em;
                        font-weight: 700; margin-bottom: 0.5rem;">
                📂 Navigate
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div style="padding: 0 0.75rem;">', unsafe_allow_html=True)
        # If a quick-action button set an override, sync the radio to that page
        nav_options = ["📊  Dashboard", "📝  Project Manager", "📅  Weekly Updates",
                        "⚠️  Risks", "🕐  Delays"]
        default_index = 0
        if page_override == "new_project":
            default_index = 1
        elif page_override == "weekly_update":
            default_index = 2

        page = st.radio(
            "Navigation",
            nav_options,
            index=default_index,
            label_visibility="collapsed",
            key="nav_radio",
        )
        st.markdown('</div>', unsafe_allow_html=True)

        # Clear the override once we've used it
        if page_override:
            del st.session_state["page_override"]

        # ── LIVE STATS BLOCK ───────────────────────────────────────────────────
        st.markdown(f"""
        <div style="margin: 1.5rem 0.75rem; padding: 1rem; background: rgba(255,255,255,0.05);
                    border-radius: 0.75rem; border-left: 3px solid #facc15;">
            <div style="font-size: 0.65rem; color: rgba(255,255,255,0.5);
                        text-transform: uppercase; letter-spacing: 0.08em; font-weight: 700;">
                LIVE STATS
            </div>
            <div style="margin-top: 0.5rem;">
                <div style="font-family: Outfit; font-size: 1.75rem; font-weight: 800; color: white;">
                    {len(projects)}
                </div>
                <div style="font-size: 0.75rem; color: rgba(255,255,255,0.7);">Active Projects</div>
            </div>
            <div style="margin-top: 0.75rem;">
                <div style="font-family: Outfit; font-size: 1.75rem; font-weight: 800; color: #facc15;">
                    {int(projects['progress'].mean()) if len(projects) else 0}%
                </div>
                <div style="font-size: 0.75rem; color: rgba(255,255,255,0.7);">Avg Progress</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    pg = page.strip()
    if pg.startswith("📊"):
        page_dashboard(projects, risks, delays, updates)
    elif pg.startswith("📝"):
        page_project_manager(projects, risks, delays, updates)
    elif pg.startswith("📅"):
        page_weekly_updates(projects, risks, delays, updates)
    elif pg.startswith("⚠️"):
        page_risks(risks, projects)
    elif pg.startswith("🕐"):
        page_delays(delays)


if __name__ == "__main__":
    main()
