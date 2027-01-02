import os
import re
import json
import base64
import html as _html
import streamlit as st
import streamlit.components.v1 as components

from links import LINKS
from styles import render_css
from scripts import render_script
from assistant import (
    render_assistant_css,
    render_assistant_html,
    render_assistant_script,
)

try:
    from github_data import fetch_projects_github, fetch_certs_github as _fetch_certs_gh
except Exception:
    def fetch_projects_github(max_count=20, return_meta=False):
        return ([], False) if return_meta else []
    def _fetch_certs_gh(return_meta=False):
        return ([], False) if return_meta else []


# ─────────────────────────────────────────────────────────────
# Paths & Static Assets
# ─────────────────────────────────────────────────────────────
_BASE_DIR = os.path.dirname(os.path.abspath(__file__))
_ASSET_DIR = os.path.join(_BASE_DIR, "attached_assets")
_PORTRAIT_FILE = os.path.join(_ASSET_DIR, "portrait_1784056692141.png")
_PAGE_ICON_FILE = os.path.join(_ASSET_DIR, "portfolio.png")
_DATA_JSON_FILE = os.path.join(_BASE_DIR, "portfolio_data.json")

st.set_page_config(
    page_title="Nishant Giri | Portfolio",
    page_icon=_PAGE_ICON_FILE if os.path.exists(_PAGE_ICON_FILE) else "💻",
    layout="wide",
    initial_sidebar_state="collapsed",
)

try:
    with open(_DATA_JSON_FILE, "r", encoding="utf-8") as _jf:
        DATA = json.load(_jf)
except Exception:
    DATA = {}

try:
    with open(_PORTRAIT_FILE, "rb") as _pf:
        PORTRAIT_B64 = "data:image/png;base64," + base64.b64encode(_pf.read()).decode()
except Exception:
    PORTRAIT_B64 = ""

PROFILE = DATA.get("profile", {})
DEVICON = "https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons"


def _render_html(markup: str) -> None:
    """Strip leading whitespace per line so Streamlit Markdown never creates code blocks."""
    cleaned = "\n".join(line.lstrip() for line in markup.splitlines() if line.strip())
    st.markdown(cleaned, unsafe_allow_html=True)


def _slugify(title: str) -> str:
    return re.sub(r"[^a-z0-9.]+", "-", title.lower()).strip("-") or "project"


# ─────────────────────────────────────────────────────────────
# Live GitHub Fetch (Projects + Certificates)
# ─────────────────────────────────────────────────────────────
gh_projects, proj_is_live = fetch_projects_github(max_count=20, return_meta=True)
gh_certs, cert_is_live = _fetch_certs_gh(return_meta=True)

all_projects = gh_projects or []
featured_projects = all_projects[:6]
more_projects = all_projects[6:]
all_certs = gh_certs or []

# Total skill count for Hero Stats Bar
_skills_dict = DATA.get("skills", {})
_skill_count = sum(len(v) for v in _skills_dict.values() if isinstance(v, list)) or 25


# ─────────────────────────────────────────────────────────────
# Skill Icon Helpers
# ─────────────────────────────────────────────────────────────
_SVG_OPENAI = '<svg viewBox="0 0 24 24"><path fill="#74AA9C" d="M22.5 10.7c0-1.5-.2-2.8-.6-4.1-.4-1.3-1-2.4-1.7-3.4-.8-1-1.8-1.8-3-2.4-1.2-.6-2.5-1-3.9-1-1.4 0-2.7.3-3.9 1-1.2.6-2.2 1.4-3 2.4-.8 1-1.4 2.1-1.7 3.4-.4 1.3-.6 2.6-.6 4.1 0 1.5.2 2.8.6 4.1.4 1.3 1 2.4 1.7 3.4.8 1 1.8 1.8 3 2.4 1.2.6 2.5 1 3.9 1 1.4 0 2.7-.3 3.9-1 1.2-.6 2.2-1.4 3-2.4.8-1 1.4-2.1 1.7-3.4.4-1.3.6-2.6.6-4.1z"/></svg>'
_SVG_POWERBI = '<svg viewBox="0 0 24 24"><path fill="#F2C411" d="M21 3H9c-1.1 0-2 .9-2 2v2H5c-1.1 0-2 .9-2 2v10c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2v-2h2c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm-2 14H7V9h12v8zm2-4h-2V7h-8V5h10v8z"/><path fill="#F2C411" d="M10 11h2v6h-2zm4-2h2v8h-2zm4-2h2v10h-2z"/></svg>'
_SVG_EXCEL = '<svg viewBox="0 0 24 24"><path fill="#217346" d="M14 2H6c-1.1 0-2 .9-2 2v16c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V8l-6-6zm1 17H9v-2h6v2zm0-4H9v-2h6v2zm0-4H9V9h6v2zm-1-5.2L16.2 8H13V4.8z"/></svg>'


def _skill_icon_html(spec: str) -> str:
    if not spec:
        return '<i class="fas fa-code" style="color:#3b82f6;font-size:1.5rem;"></i>'
    if spec == "openai":
        return _SVG_OPENAI
    if spec == "powerbi":
        return _SVG_POWERBI
    if spec == "excel":
        return _SVG_EXCEL
    if spec.startswith("devicon:"):
        path = spec.split("devicon:", 1)[1]
        return f'<img src="{DEVICON}/{path}" alt="">'
    if spec.startswith("fa:"):
        parts = spec.split(":")
        cls = parts[1] if len(parts) > 1 else "fas fa-code"
        col = parts[2] if len(parts) > 2 else "#3b82f6"
        return f'<i class="{cls}" style="color:{col};font-size:1.5rem;"></i>'
    return spec


# SVG Project Icons cycled across live project cards
_PROJECT_SVGS = [
    '<path d="M12 2L2 7l10 5 10-5-10-5z"/><path d="M2 17l10 5 10-5"/><path d="M2 12l10 5 10-5"/>',
    '<rect x="2" y="3" width="20" height="14" rx="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/>',
    '<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>',
    '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9c.26.6.85 1 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/>',
    '<path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/>',
    '<polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/>',
]

# ─────────────────────────────────────────────────────────────
# 1. Inject CSS (Main + Terminal Assistant)
# ─────────────────────────────────────────────────────────────
st.markdown(render_css(), unsafe_allow_html=True)
st.markdown(render_assistant_css(), unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# 2. Floating Liquid Glass Navbar + Mobile Tab Bar
# ─────────────────────────────────────────────────────────────
_handle = _html.escape(PROFILE.get("handle", "nishant"))
_more_nav_link = '<a href="#more-projects">More</a>' if more_projects else ""
_more_sheet_link = '<a href="#more-projects">More Projects</a>' if more_projects else ""

_render_html(f"""
<nav class="navbar" aria-label="Primary">
  <div class="nav-container glass">
    <a href="#hero" class="nav-logo">
      <span class="logo-prompt">~/</span>{_handle}<span class="logo-cursor">_</span>
    </a>
    <div class="nav-links" id="nav-links">
      <a href="#about">About</a>
      <a href="#skills">Skills</a>
      <a href="#experience">Experience</a>
      <a href="#projects">Projects</a>
      {_more_nav_link}
      <a href="#certifications">Certifications</a>
      <a href="#achievements">Achievements</a>
      <a href="#building">Building</a>
      <a href="#contact">Contact</a>
    </div>
    <button id="theme-toggle" class="theme-switch" aria-label="Toggle Dark Mode" title="Switch Theme">
      <div class="switch-handle"></div>
    </button>
  </div>
</nav>

<nav class="tab-bar glass" aria-label="Sections">
  <a href="#hero" class="tab-item" data-tab="hero">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/></svg>
    <span>Home</span>
  </a>
  <a href="#experience" class="tab-item" data-tab="experience">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/></svg>
    <span>Work</span>
  </a>
  <a href="#projects" class="tab-item" data-tab="projects">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>
    <span>Projects</span>
  </a>
  <a href="#contact" class="tab-item" data-tab="contact">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>
    <span>Contact</span>
  </a>
  <button type="button" class="tab-item" id="tab-more" data-tab="more" aria-expanded="false" aria-controls="tab-sheet">
    <svg viewBox="0 0 24 24" fill="currentColor"><circle cx="5" cy="12" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="19" cy="12" r="2"/></svg>
    <span>More</span>
  </button>
</nav>

<div class="tab-sheet glass" id="tab-sheet" hidden>
  <a href="#about">About</a>
  <a href="#skills">Skills</a>
  {_more_sheet_link}
  <a href="#certifications">Certifications</a>
  <a href="#achievements">Achievements</a>
  <a href="#building">Currently Building</a>
</div>
""")

# ─────────────────────────────────────────────────────────────
# 3. Hero Section
# ─────────────────────────────────────────────────────────────
_name = _html.escape(PROFILE.get("name", "Nishant Giri"))
_headline = _html.escape(PROFILE.get("headline", "B.Tech CSE · IET Lucknow"))
_first_phrase = _html.escape((PROFILE.get("typing_phrases") or ["AI-Powered Applications"])[0])
_portrait_markup = (
    f'<img src="{PORTRAIT_B64}" alt="{_name}">'
    if PORTRAIT_B64
    else f'<span style="font-size:4rem;font-weight:700;font-family:var(--font-mono);">NG</span>'
)

_render_html(f"""
<section id="hero" class="hero">
  <canvas id="hero-canvas" class="hero-canvas"></canvas>
  <div class="container">
    <div class="hero-content">
      <div class="profile-image-wrapper">
        <div class="profile-image">{_portrait_markup}</div>
      </div>
      <div class="hero-text">
        <p class="hero-greeting">Hello, I'm</p>
        <h1 class="hero-name">{_name}</h1>
        <p class="hero-title">{_headline}</p>
        <p class="hero-subtitle">I build <span id="hero-typing" class="hero-typing-text">{_first_phrase}</span><span class="hero-typing-cursor">|</span></p>
        <div class="hero-buttons">
          <a href="{LINKS['resume']}" target="_blank" rel="noopener noreferrer" class="btn btn-outline">Download Resume</a>
          <a href="#contact" class="btn btn-filled">Contact Info</a>
        </div>
        <div class="social-links">
          <a href="{LINKS['linkedin']}" target="_blank" rel="noopener noreferrer" aria-label="LinkedIn">
            <svg viewBox="0 0 24 24" fill="currentColor"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>
          </a>
          <a href="{LINKS['github']}" target="_blank" rel="noopener noreferrer" aria-label="GitHub">
            <svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99.105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57A12.02 12.02 0 0024 12c0-6.63-5.37-12-12-12z"/></svg>
          </a>
          <a href="{LINKS['instagram']}" target="_blank" rel="noopener noreferrer" aria-label="Instagram">
            <svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zm0-2.163c-3.259 0-3.667.014-4.947.072-4.358.2-6.78 2.618-6.98 6.98-.059 1.281-.073 1.689-.073 4.948 0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98 1.281.058 1.689.072 4.948.072 3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98-1.281-.059-1.69-.073-4.949-.073zm0 5.838c-3.403 0-6.162 2.759-6.162 6.162s2.759 6.163 6.162 6.163 6.162-2.759 6.162-6.163c0-3.403-2.759-6.162-6.162-6.162zm0 10.162c-2.209 0-4-1.79-4-4 0-2.209 1.791-4 4-4s4 1.791 4 4c0 2.21-1.791 4-4 4zm6.406-11.845c-.796 0-1.441.645-1.441 1.44s.645 1.44 1.441 1.44c.795 0 1.439-.645 1.439-1.44s-.644-1.44-1.439-1.44z"/></svg>
          </a>
        </div>
      </div>
    </div>

    <div class="hero-stats-bar reveal-item">
      <div class="hero-stat">
        <span class="hero-stat-num">{max(len(all_projects), 4)}+</span>
        <span class="hero-stat-label">Projects</span>
      </div>
      <div class="hero-stat-div"></div>
      <div class="hero-stat">
        <span class="hero-stat-num">{_skill_count}+</span>
        <span class="hero-stat-label">Technologies</span>
      </div>
      <div class="hero-stat-div"></div>
      <div class="hero-stat">
        <span class="hero-stat-num">{len(all_certs)}</span>
        <span class="hero-stat-label">Certifications</span>
      </div>
      <div class="hero-stat-div"></div>
      <div class="hero-stat">
        <span class="hero-stat-num">{_html.escape(str(PROFILE.get('years_coding', '2+')))}</span>
        <span class="hero-stat-label">Years Coding</span>
      </div>
    </div>
  </div>
  <a href="#about" class="scroll-indicator" aria-label="Scroll to About">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="6 9 12 15 18 9"></polyline></svg>
  </a>
</section>
""")

# ─────────────────────────────────────────────────────────────
# 4. About Section (macOS profile.json + Education + ask-nishant Terminal)
# ─────────────────────────────────────────────────────────────
_json_skills = PROFILE.get("json_skills", ["Python", "Machine Learning", "LLMs & RAG", "MySQL"])
_json_skills_lines = "".join(
    f'<div class="code-line code-indent"><span class="code-string">"{_html.escape(s)}"</span>'
    f'{"" if idx == len(_json_skills) - 1 else "<span class=\"code-comma\">,</span>"}</div>'
    for idx, s in enumerate(_json_skills)
)

_edu_cards_html = ""
for edu in DATA.get("education", []):
    edu_url = _html.escape(edu.get("url", "#"))
    _edu_cards_html += (
        f'<a href="{edu_url}" target="_blank" rel="noopener noreferrer" class="edu-half">'
        '<div class="edu-monogram">IET</div>'
        '<div class="edu-info">'
        f'<span class="edu-badge">{_html.escape(edu.get("degree", "B.Tech CSE"))}</span>'
        f'<h3 class="edu-name">{_html.escape(edu.get("full_org") or edu.get("org", ""))}</h3>'
        f'<p class="edu-detail">{_html.escape(edu.get("date", ""))} &middot; {_html.escape(edu.get("location", ""))}</p>'
        '</div>'
        '</a>'
    )

_assistant_html = render_assistant_html(
    handle=PROFILE.get("handle", "nishant"),
    suggestions=[
        "what did he build at bharat work?",
        "tell me about his live projects",
        "what skills and certifications does he have?",
    ],
)

_render_html(f"""
<section id="about" class="section">
  <div class="container">
    <p class="section-subtitle">Get to Know More</p>
    <h2 class="section-title">About Me</h2>

    <div class="about-content">
      <div class="about-image-wrapper reveal-item">
        <div class="about-creative-card">
          <div class="creative-card-header">
            <span class="card-dot red" title="Close"></span>
            <span class="card-dot yellow" title="Minimize"></span>
            <span class="card-dot green" title="Expand"></span>
            <span class="card-filename">profile.json</span>
          </div>
          <div class="creative-card-body" contenteditable="true" spellcheck="false">
            <div class="code-line"><span class="code-bracket">{{</span></div>
            <div class="code-line code-indent"><span class="code-key">"name"</span><span class="code-colon">:</span> <span class="code-string">"{_name}"</span><span class="code-comma">,</span></div>
            <div class="code-line code-indent"><span class="code-key">"role"</span><span class="code-colon">:</span> <span class="code-string">"{_html.escape(PROFILE.get('role', 'AI/ML & Python Engineer'))}"</span><span class="code-comma">,</span></div>
            <div class="code-line code-indent"><span class="code-key">"degree"</span><span class="code-colon">:</span> <span class="code-string">"{_html.escape(PROFILE.get('degree_short', 'B.Tech CSE (IET Lucknow)'))}"</span><span class="code-comma">,</span></div>
            <div class="code-line code-indent"><span class="code-key">"projects"</span><span class="code-colon">:</span> <span class="code-number">{len(all_projects)}</span><span class="code-comma">,</span></div>
            <div class="code-line code-indent"><span class="code-key">"certificates"</span><span class="code-colon">:</span> <span class="code-number">{len(all_certs)}</span><span class="code-comma">,</span></div>
            <div class="code-line code-indent"><span class="code-key">"focus"</span><span class="code-colon">:</span> <span class="code-bracket">[</span></div>
            {_json_skills_lines}
            <div class="code-line code-indent"><span class="code-bracket">]</span><span class="code-comma">,</span></div>
            <div class="code-line code-indent"><span class="code-key">"status"</span><span class="code-colon">:</span> <span class="code-string code-green">"{_html.escape(PROFILE.get('status', 'open to opportunities'))}"</span><span class="cursor-blink">&#9611;</span></div>
            <div class="code-line"><span class="code-bracket">}}</span></div>
          </div>
        </div>
        <div class="card-restore-btn" title="Restore profile.json">
          <div class="restore-dot"></div>
        </div>
      </div>

      <div class="about-details reveal-item">
        <div class="edu-split-card">
          <div class="edu-card-label">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="14" height="14">
              <path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>
            </svg>
            Education
          </div>
          <div class="edu-split-row">{_edu_cards_html}</div>
        </div>
        <div class="about-text">
          <p>{_html.escape(PROFILE.get('about', ''))}</p>
        </div>
      </div>
    </div>

    {_assistant_html}
  </div>
  <a href="#skills" class="scroll-indicator" aria-label="Scroll to Skills">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="6 9 12 15 18 9"></polyline></svg>
  </a>
</section>
""")

# ─────────────────────────────────────────────────────────────
# 5. Skills Section
# ─────────────────────────────────────────────────────────────
_skill_categories = [
    ("Languages", _skills_dict.get("languages", [])),
    ("AI / ML & Frameworks", _skills_dict.get("libraries", [])),
    ("Databases & Cloud", _skills_dict.get("databases", [])),
    ("Tools & Platforms", _skills_dict.get("tools", [])),
]

_skills_blocks = ""
for cat_title, items in _skill_categories:
    if not items:
        continue
    cards = "".join(
        f'<div class="skill-item reveal-item">'
        f'<div class="skill-logo">{_skill_icon_html(it.get("icon", ""))}</div>'
        f'<span>{_html.escape(it.get("name", ""))}</span>'
        f'</div>'
        for it in items if it.get("name")
    )
    _skills_blocks += (
        '<div class="skill-category">'
        f'<h3 class="category-title">{_html.escape(cat_title)}</h3>'
        f'<div class="skills-grid">{cards}</div>'
        '</div>'
    )

_render_html(f"""
<section id="skills" class="section">
  <div class="container">
    <p class="section-subtitle">Explore My</p>
    <h2 class="section-title">Skills &amp; Technologies</h2>
    <div class="skills-container">{_skills_blocks}</div>
  </div>
  <a href="#experience" class="scroll-indicator" aria-label="Scroll to Experience">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="6 9 12 15 18 9"></polyline></svg>
  </a>
</section>
""")

# ─────────────────────────────────────────────────────────────
# 6. Experience Section
# ─────────────────────────────────────────────────────────────
_exp_cards = ""
for exp in DATA.get("experience", []):
    theme = exp.get("theme", "emerald")
    badge = "&#9679; Live" if exp.get("ongoing") else "&#10003; Done"
    bullets_html = "".join(f"<li>{_html.escape(b)}</li>" for b in exp.get("bullets", []))
    tags_html = "".join(f'<span class="chip">{_html.escape(t)}</span>' for t in exp.get("tags", []))
    _exp_cards += (
        '<div class="exp-card reveal-item">'
        f'<div class="exp-card-header exp-header-{_html.escape(theme)}">'
        '<div class="exp-header-top">'
        f'<span class="exp-badge">{badge}</span>'
        f'<span class="exp-year">{_html.escape(exp.get("year", ""))}</span>'
        '</div>'
        f'<div class="exp-company-logo">{_html.escape(exp.get("logo_text", "XP"))}</div>'
        f'<h3 class="exp-role">{_html.escape(exp.get("title", ""))}</h3>'
        f'<span class="exp-company-name">{_html.escape(exp.get("org", ""))}</span>'
        f'<span class="exp-company-sub">{_html.escape(exp.get("location", ""))}</span>'
        '</div>'
        '<div class="exp-card-body">'
        '<div class="exp-stats">'
        f'<div class="exp-stat"><span class="exp-stat-value">{_html.escape(exp.get("start", "—"))}</span><span class="exp-stat-label">Start</span></div>'
        '<div class="exp-stat-divider"></div>'
        f'<div class="exp-stat"><span class="exp-stat-value">{_html.escape(exp.get("end", "Present"))}</span><span class="exp-stat-label">End</span></div>'
        '<div class="exp-stat-divider"></div>'
        f'<div class="exp-stat"><span class="exp-stat-value">{_html.escape(exp.get("duration", "—"))}</span><span class="exp-stat-label">Duration</span></div>'
        '</div>'
        f'<ul class="exp-bullets">{bullets_html}</ul>'
        f'<div class="chip-row">{tags_html}</div>'
        '</div>'
        '</div>'
    )

_render_html(f"""
<section id="experience" class="section">
  <div class="container">
    <p class="section-subtitle">My Journey</p>
    <h2 class="section-title">Experience</h2>
    <div class="exp-cards-grid">{_exp_cards}</div>
  </div>
  <a href="#projects" class="scroll-indicator" aria-label="Scroll to Projects">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="6 9 12 15 18 9"></polyline></svg>
  </a>
</section>
""")

# ─────────────────────────────────────────────────────────────
# 7. Projects Section (Live from GitHub)
# ─────────────────────────────────────────────────────────────
_proj_cards_html = ""
for idx, p in enumerate(featured_projects):
    num = f"{idx + 1:02d}"
    grad = f"proj-grad-{idx % 6}"
    icon_svg = _PROJECT_SVGS[idx % len(_PROJECT_SVGS)]
    role_pill = f'<span class="project-role-pill">{_html.escape(p["role"])}</span>' if p.get("role") else ""
    chips_html = "".join(f'<span class="chip">{_html.escape(t)}</span>' for t in p.get("tech", ["Code"])[:5])
    demo_btn = (
        f'<a href="{_html.escape(p["preview"])}" target="_blank" rel="noopener noreferrer" class="btn btn-filled btn-sm">Live Demo</a>'
        if p.get("has_live")
        else ""
    )
    _proj_cards_html += (
        '<div class="project-card reveal-item">'
        f'<div class="project-header {grad}">'
        f'<span class="project-id">[ {num} ]</span>'
        f'<div class="project-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">{icon_svg}</svg></div>'
        f'<h3 class="project-name">{_html.escape(p.get("title", "Project"))}</h3>'
        f'{role_pill}'
        '</div>'
        '<div class="project-card-body">'
        f'<div class="chip-row">{chips_html}</div>'
        f'<p class="project-description">{_html.escape(p.get("desc", ""))}</p>'
        '<div class="project-buttons">'
        f'<a href="{_html.escape(p.get("source", LINKS["github"]))}" target="_blank" rel="noopener noreferrer" class="btn btn-outline btn-sm">Source Code</a>'
        f'{demo_btn}'
        '</div>'
        '</div>'
        '</div>'
    )

_proj_live_pill = (
    f'<span class="live-dot"></span> {len(all_projects)} repos · live from GitHub'
    if proj_is_live
    else f'<i class="fas fa-code"></i> {len(all_projects)} featured projects'
)

_render_html(f"""
<section id="projects" class="section">
  <div class="container">
    <p class="section-subtitle">Browse My Recent</p>
    <h2 class="section-title">Projects</h2>
    <div class="live-pill-wrap"><span class="live-pill">{_proj_live_pill}</span></div>
    <div class="projects-grid">{_proj_cards_html}</div>
  </div>
  <a href="#{'more-projects' if more_projects else 'certifications'}" class="scroll-indicator" aria-label="Scroll Down">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="6 9 12 15 18 9"></polyline></svg>
  </a>
</section>
""")

# ─────────────────────────────────────────────────────────────
# 7b. More Projects — Expandable Code-Style Accordion (when > 6 live repos)
# ─────────────────────────────────────────────────────────────
if more_projects:
    _more_rows = ""
    for idx, p in enumerate(more_projects, start=7):
        num = f"{idx:02d}"
        slug = _slugify(p.get("title", "project"))
        tags_str = " · ".join(_html.escape(t) for t in p.get("tech", []))
        live_link = (
            f'<a href="{_html.escape(p["preview"])}" target="_blank" rel="noopener noreferrer" class="repo-link-mini">Live Demo &#8599;</a>'
            if p.get("has_live")
            else ""
        )
        _more_rows += (
            '<div class="repo-expand-item reveal-item">'
            '<div class="repo-title-bar">'
            f'<span class="repo-num">{num}</span>'
            f'<div class="repo-path">src/projects/<span>{_html.escape(slug)}</span></div>'
            '<span class="expand-icon-plus">+</span>'
            '</div>'
            '<div class="repo-expand-content">'
            '<div class="repo-content-inner">'
            '<div class="repo-line-numbers">1<br>2<br>3<br>4</div>'
            '<div class="repo-details">'
            f'<h3 class="repo-name-mini">{_html.escape(p.get("title", ""))}</h3>'
            f'<p class="repo-description-mini">{_html.escape(p.get("desc", ""))}</p>'
            '<div class="repo-meta-mini">'
            f'<span class="repo-date-mini">{tags_str}</span>'
            f'{live_link}'
            f'<a href="{_html.escape(p.get("source", LINKS["github"]))}" target="_blank" rel="noopener noreferrer" class="repo-link-mini">View on GitHub &#8599;</a>'
            '</div>'
            '</div>'
            '</div>'
            '</div>'
            '</div>'
        )

    _render_html(f"""
    <section id="more-projects" class="section">
      <div class="container">
        <p class="section-subtitle">Also on GitHub</p>
        <h2 class="section-title">More Projects</h2>
        <div class="github-repos">{_more_rows}</div>
        <p class="more-projects-footer">
          <a href="{LINKS['github']}?tab=repositories" target="_blank" rel="noopener noreferrer" class="more-projects-all">
            See all repositories on GitHub &#8599;
          </a>
        </p>
      </div>
    </section>
    """)

# ─────────────────────────────────────────────────────────────
# 8. Certifications Section (Live from GitHub + PDF Modal)
# ─────────────────────────────────────────────────────────────
_cert_cards_html = ""
for c in all_certs:
    c_theme = _html.escape(c.get("theme", "slate"))
    c_name = _html.escape(c.get("name", "Certificate"))
    c_issuer = _html.escape(c.get("issuer") or "Verified Credential")
    c_status = _html.escape(c.get("status", "Certified"))
    c_raw = _html.escape(c.get("raw_url") or c.get("link", "#"))
    c_link = _html.escape(c.get("link", "#"))
    c_logo = c.get("logo_html", '<i class="fas fa-certificate" style="color:#1e293b;font-size:1.4rem;"></i>')

    _cert_cards_html += (
        '<div class="cert-card reveal-item">'
        f'<div class="cert-card-header cert-header-{c_theme}">'
        f'<div class="cert-badge">{c_logo}</div>'
        '<div class="cert-header-text">'
        f'<span class="cert-issuer">{c_issuer}</span>'
        '<span class="cert-type">PDF Credential</span>'
        '</div>'
        f'<div class="cert-ribbon">{c_status}</div>'
        '</div>'
        '<div class="cert-card-body">'
        f'<h3 class="cert-title">{c_name}</h3>'
        '<div class="cert-meta">'
        f'<div class="cert-meta-item"><span class="cert-meta-label">Issuer</span><span class="cert-meta-value">{c_issuer}</span></div>'
        f'<div class="cert-meta-item"><span class="cert-meta-label">Status</span><span class="cert-meta-value">{c_status}</span></div>'
        '</div>'
        '<div class="cert-btn-group">'
        f'<button type="button" class="cert-btn open-cert-modal" data-url="{c_raw}" data-name="{c_name}">Preview PDF</button>'
        f'<a href="{c_link}" target="_blank" rel="noopener noreferrer" class="cert-btn cert-btn-verify">GitHub &#8599;</a>'
        '</div>'
        '</div>'
        '</div>'
    )

_cert_live_pill = (
    f'<span class="live-dot"></span> {len(all_certs)} certs · live from GitHub'
    if cert_is_live
    else f'<i class="fas fa-certificate"></i> {len(all_certs)} verified credentials'
)

_render_html(f"""
<section id="certifications" class="section">
  <div class="container">
    <p class="section-subtitle">Verified Credentials</p>
    <h2 class="section-title">Certifications</h2>
    <div class="live-pill-wrap"><span class="live-pill">{_cert_live_pill}</span></div>
    <div class="certs-grid">{_cert_cards_html}</div>
  </div>
  <a href="#achievements" class="scroll-indicator" aria-label="Scroll to Achievements">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="6 9 12 15 18 9"></polyline></svg>
  </a>
</section>
""")

# ─────────────────────────────────────────────────────────────
# 9. Achievements & Leadership Section
# ─────────────────────────────────────────────────────────────
_ach_items = DATA.get("achievements", [])
_ach_groups = [
    ("Top Results", {"winner", "finalist", "record"}),
    ("Leadership", {"role"}),
    ("Hackathons & Events", {"participant"}),
]

_ach_board_html = ""
_group_num = 0
for grp_title, kinds in _ach_groups:
    members = [a for a in _ach_items if a.get("kind", "winner") in kinds]
    if not members:
        continue
    _group_num += 1
    lis = "".join(
        '<li class="ach-item reveal-item">'
        '<div class="ach-meta">'
        f'<span class="ach-label">{_html.escape(a.get("label", "Highlight"))}</span>'
        f'<span class="ach-date">{_html.escape(a.get("date", ""))}</span>'
        '</div>'
        f'<h4 class="ach-title">{_html.escape(a.get("title", ""))}</h4>'
        f'<p class="ach-org">{_html.escape(a.get("org", ""))}</p>'
        f'<p class="ach-text">{_html.escape(a.get("text", ""))}</p>'
        '</li>'
        for a in members
    )
    _ach_board_html += (
        '<div class="ach-group">'
        f'<h3 class="ach-group-title"><span>{_group_num:02d}</span>{_html.escape(grp_title)}</h3>'
        f'<ul class="ach-grid">{lis}</ul>'
        '</div>'
    )

_render_html(f"""
<section id="achievements" class="section">
  <div class="container">
    <p class="section-subtitle">Highlights</p>
    <h2 class="section-title">Achievements &amp; Leadership</h2>
    <div class="ach-board">{_ach_board_html}</div>
  </div>
  <a href="#building" class="scroll-indicator" aria-label="Scroll to Currently Building">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="6 9 12 15 18 9"></polyline></svg>
  </a>
</section>
""")

# ─────────────────────────────────────────────────────────────
# 10. Currently Building Section
# ─────────────────────────────────────────────────────────────
_building_cards = ""
for b in DATA.get("building", []):
    stack_html = "".join(f'<span class="chip">{_html.escape(t)}</span>' for t in b.get("stack", []))
    repo_link = (
        f'<a href="{_html.escape(b["repo"])}" target="_blank" rel="noopener noreferrer" class="building-gh-link">View Repo &#8599;</a>'
        if b.get("repo")
        else ""
    )
    _building_cards += (
        '<div class="building-card reveal-item">'
        '<div class="building-card-top">'
        '<span class="building-pulse"></span>'
        '<span class="building-status">In Progress</span>'
        '</div>'
        f'<h3 class="building-name">{_html.escape(b.get("name", ""))}</h3>'
        f'<p class="building-desc">{_html.escape(b.get("description", ""))}</p>'
        f'<div class="chip-row">{stack_html}</div>'
        f'{repo_link}'
        '</div>'
    )

_render_html(f"""
<section id="building" class="section">
  <div class="container">
    <p class="section-subtitle">Always Shipping</p>
    <h2 class="section-title">Currently Building</h2>
    <p class="building-subtitle">Active engineering projects in development — architectures underway, demos coming soon.</p>
    <div class="building-grid">{_building_cards}</div>
  </div>
  <a href="#contact" class="scroll-indicator" aria-label="Scroll to Contact">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="6 9 12 15 18 9"></polyline></svg>
  </a>
</section>
""")

# ─────────────────────────────────────────────────────────────
# 11. Contact Section + Modals + Footer
# ─────────────────────────────────────────────────────────────
_email = _html.escape(LINKS.get("email", "nishantgiri@example.com"))

_render_html(f"""
<section id="contact" class="section">
  <div class="container">
    <p class="section-subtitle">Get in Touch</p>
    <h2 class="section-title">Contact Me</h2>

    <div class="contact-bar-wrap reveal-item">
      <div class="contact-bar">
        <button type="button" class="contact-segment" id="open-email-modal" aria-label="Email" title="Email">
          <svg viewBox="0 0 24 24" fill="#EA4335" class="brand-icon"><path d="M20 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4l-8 5-8-5V6l8 5 8-5v2z"/></svg>
        </button>
        <a href="{LINKS['linkedin']}" target="_blank" rel="noopener noreferrer" class="contact-segment" aria-label="LinkedIn" title="LinkedIn">
          <svg viewBox="0 0 24 24" fill="#0A66C2" class="brand-icon"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>
        </a>
        <a href="{LINKS['github']}" target="_blank" rel="noopener noreferrer" class="contact-segment" aria-label="GitHub" title="GitHub">
          <svg viewBox="0 0 24 24" fill="currentColor" class="brand-icon" style="color:var(--color-text-primary);"><path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99.105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57A12.02 12.02 0 0024 12c0-6.63-5.37-12-12-12z"/></svg>
        </a>
        <a href="{LINKS['instagram']}" target="_blank" rel="noopener noreferrer" class="contact-segment" aria-label="Instagram" title="Instagram">
          <svg viewBox="0 0 24 24" fill="#E1306C" class="brand-icon"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zm0-2.163c-3.259 0-3.667.014-4.947.072-4.358.2-6.78 2.618-6.98 6.98-.059 1.281-.073 1.689-.073 4.948 0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98 1.281.058 1.689.072 4.948.072 3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98-1.281-.059-1.69-.073-4.949-.073zm0 5.838c-3.403 0-6.162 2.759-6.162 6.162s2.759 6.163 6.162 6.163 6.162-2.759 6.162-6.163c0-3.403-2.759-6.162-6.162-6.162zm0 10.162c-2.209 0-4-1.79-4-4 0-2.209 1.791-4 4-4s4 1.791 4 4c0 2.21-1.791 4-4 4zm6.406-11.845c-.796 0-1.441.645-1.441 1.44s.645 1.44 1.441 1.44c.795 0 1.439-.645 1.439-1.44s-.644-1.44-1.439-1.44z"/></svg>
        </a>
      </div>
    </div>

    <div class="quick-message-wrap reveal-item">
      <form class="quick-form" id="contact-form">
        <div class="form-header-info">
          <span class="info-item">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" width="14" height="14"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
            Timezone: IST (UTC+5:30)
          </span>
          <span class="info-divider"></span>
          <span class="info-item">Response within 24 hours</span>
        </div>

        <div class="form-row">
          <div class="form-group">
            <label for="cf-name">Name</label>
            <input type="text" id="cf-name" name="name" placeholder="Your name" required>
          </div>
          <div class="form-group">
            <label for="cf-email">Email</label>
            <input type="email" id="cf-email" name="email" placeholder="your.email@example.com" required>
          </div>
        </div>
        <div class="form-group">
          <label for="cf-subject">Subject</label>
          <input type="text" id="cf-subject" name="subject" placeholder="Opportunity / Collaboration" required>
        </div>
        <div class="form-group">
          <label for="cf-message">Message</label>
          <textarea id="cf-message" name="message" rows="4" placeholder="Write your message..." required></textarea>
        </div>
        <button type="submit" class="btn btn-filled btn-submit">
          <span class="btn-content">Send Message</span>
          <svg class="btn-icon-send" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
            <path d="M22 2L11 13M22 2L15 22L11 13L2 9L22 2Z"/>
          </svg>
        </button>
        <div id="form-status" class="form-status"></div>
      </form>
    </div>
  </div>
</section>

<footer class="portfolio-footer">
  <div class="footer-nav">
    <a href="#about">About</a>
    <a href="#skills">Skills</a>
    <a href="#experience">Experience</a>
    <a href="#projects">Projects</a>
    <a href="#certifications">Certifications</a>
    <a href="#contact">Contact</a>
  </div>
  <p style="margin:0;">&copy; 2026 {_name} &middot; Built with Python &amp; Streamlit</p>
</footer>

<!-- Email Modal -->
<div id="email-modal" class="modal-overlay" role="dialog" aria-modal="true" aria-label="Email">
  <div class="email-modal-box">
    <div class="email-modal-icon">
      <svg viewBox="0 0 24 24" fill="#EA4335" width="32" height="32"><path d="M20 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4l-8 5-8-5V6l8 5 8-5v2z"/></svg>
    </div>
    <p class="email-modal-label">Email Address</p>
    <p class="email-modal-address">{_email}</p>
    <div class="email-modal-actions">
      <button type="button" class="btn btn-outline btn-sm" id="copy-email-btn">Copy Address</button>
      <a href="https://mail.google.com/mail/?view=cm&fs=1&to={_email}" target="_blank" rel="noopener noreferrer" class="btn btn-filled btn-sm">Send Email</a>
    </div>
    <p class="email-modal-hint" id="copy-email-hint"></p>
    <button type="button" class="modal-close-text js-close-modal">Close</button>
  </div>
</div>

<!-- Certificate PDF Modal -->
<div id="cert-modal" class="modal-overlay" role="dialog" aria-modal="true" aria-label="Certificate Preview">
  <div class="cert-modal-box">
    <div class="cert-modal-header">
      <span class="cert-modal-title" id="cert-modal-title">Certificate</span>
      <button type="button" class="cert-modal-close js-close-modal" title="Close">&#10005;</button>
    </div>
    <div class="cert-modal-body">
      <div class="cert-modal-loading" id="cert-modal-loading">
        <i class="fas fa-spinner fa-spin" style="font-size:1.5rem;"></i>
        Loading certificate...
      </div>
      <iframe id="cert-modal-iframe" src=""></iframe>
    </div>
  </div>
</div>
""")

# ─────────────────────────────────────────────────────────────
# 12. Inject Client-Side JavaScript (Main + Terminal Assistant)
# ─────────────────────────────────────────────────────────────
_script_html = render_script(
    typing_phrases=PROFILE.get("typing_phrases", ["AI-Powered Applications"]),
    email_address=LINKS.get("email", "nishantgiri@example.com"),
    formspree_url=LINKS.get("formspree", "https://formspree.io/f/xkjjjkgz"),
) + render_assistant_script(
    data=DATA,
    projects=all_projects,
    certs=all_certs,
    links=LINKS,
)

try:
    st.html(_script_html, unsafe_allow_javascript=True)
except TypeError:
    components.html(_script_html, height=0)
