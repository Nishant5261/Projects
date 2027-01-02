"""
Clean Minimal + Liquid Glass stylesheet for the Streamlit portfolio.
Uses pure CSS custom properties so light/dark mode flips instantaneously
on the client without any Streamlit rerun.
"""


def render_css() -> str:
    return """
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&family=Fira+Code:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">

<style>
/* ===================================
   Clean Minimal Design System
   =================================== */
:root {
    --color-bg: #FFFFFF;
    --color-text-primary: #000000;
    --color-text-secondary: #555555;
    --color-border: #E0E0E0;
    --color-accent: #000000;
    --color-surface: #F8F9FA;
    --color-glass: rgba(255, 255, 255, 0.72);
    --color-glass-border: rgba(255, 255, 255, 0.7);
    --color-glass-shadow: 0 10px 35px rgba(0, 0, 0, 0.08), inset 0 1px 0 rgba(255, 255, 255, 0.9);
    --font-primary: 'Poppins', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    --font-mono: 'Fira Code', monospace;
    --max-width: 1200px;
    --transition: 0.3s ease;
}

:root[data-theme="dark"],
body[data-theme="dark"] {
    --color-bg: #0A0A0B;
    --color-text-primary: #F8F9FA;
    --color-text-secondary: #A0A0A8;
    --color-border: #2A2A2E;
    --color-accent: #FFFFFF;
    --color-surface: #121214;
    --color-glass: rgba(18, 18, 22, 0.78);
    --color-glass-border: rgba(255, 255, 255, 0.12);
    --color-glass-shadow: 0 12px 40px rgba(0, 0, 0, 0.55), inset 0 1px 0 rgba(255, 255, 255, 0.12);
}

/* ===================================
   Streamlit Chrome Reset & Base
   =================================== */
*, *::before, *::after {
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
    overflow-x: hidden;
}

html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    font-family: var(--font-primary) !important;
    background-color: var(--color-bg) !important;
    color: var(--color-text-primary) !important;
    transition: background-color 0.4s cubic-bezier(0.4, 0, 0.2, 1), color 0.4s cubic-bezier(0.4, 0, 0.2, 1);
}

header[data-testid="stHeader"],
footer,
section[data-testid="stSidebar"],
div[data-testid="stToolbar"],
div[data-testid="stDecoration"],
#MainMenu {
    display: none !important;
}

.block-container,
div[data-testid="stMainBlockContainer"] {
    padding: 0 !important;
    max-width: 100% !important;
    margin: 0 !important;
}

div[data-testid="stVerticalBlock"] {
    gap: 0 !important;
}

div[data-testid="stMarkdownContainer"] {
    width: 100% !important;
}

[data-testid="stHeaderActionElements"] a[aria-label="Link to heading"] {
    display: none !important;
}

/* Preserve Font Awesome icon families */
.fa, .fas, .far, .fal, .fad, .fa-solid, .fa-regular, .fa-classic {
    font-family: "Font Awesome 6 Free" !important;
    font-weight: 900 !important;
}
.fab, .fa-brands {
    font-family: "Font Awesome 6 Brands" !important;
    font-weight: 400 !important;
}

::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: var(--color-bg); }
::-webkit-scrollbar-thumb { background: var(--color-border); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: var(--color-text-secondary); }

/* ===================================
   Liquid Glass Surface
   =================================== */
.glass {
    background: var(--color-glass);
    backdrop-filter: blur(18px) saturate(160%);
    -webkit-backdrop-filter: blur(18px) saturate(160%);
    border: 1px solid var(--color-glass-border);
    box-shadow: var(--color-glass-shadow);
}

/* ===================================
   Floating Pill Navigation
   =================================== */
.navbar {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    z-index: 9990;
    padding: calc(0.75rem + env(safe-area-inset-top)) 1rem 0;
    pointer-events: none;
}

.nav-container {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 1rem;
    max-width: calc(var(--max-width) - 2rem);
    margin: 0 auto;
    padding: 0.55rem 0.65rem 0.55rem 1.5rem;
    border-radius: 999px;
    pointer-events: auto;
}

.nav-logo {
    font-size: 1.3rem;
    font-weight: 700;
    color: var(--color-text-primary) !important;
    text-decoration: none !important;
    font-family: var(--font-mono) !important;
    display: flex;
    align-items: center;
    white-space: nowrap;
}

.logo-prompt {
    color: var(--color-text-secondary);
    margin-right: -1px;
}

.logo-cursor {
    display: inline-block;
    color: var(--color-text-primary);
    margin-left: 2px;
    animation: terminalBlink 1s step-end infinite;
}

@keyframes terminalBlink {
    50% { opacity: 0; }
}

.nav-links {
    display: flex;
    gap: 0.15rem;
    align-items: center;
}

.nav-links a {
    position: relative;
    text-decoration: none !important;
    color: var(--color-text-secondary) !important;
    font-size: calc(0.95rem + 2px);
    font-weight: 500;
    padding: 0.45rem 0.8rem;
    border-radius: 999px;
    transition: color 0.25s ease, background-color 0.25s ease, transform 0.25s ease;
    white-space: nowrap;
}

.nav-links a::after {
    content: "";
    position: absolute;
    left: 0.8rem;
    right: 0.8rem;
    bottom: 0.2rem;
    height: 2px;
    border-radius: 999px;
    background: #3B82F6;
    transform: scaleX(0);
    transition: transform 0.25s ease;
}

.nav-links a:hover {
    color: var(--color-text-primary) !important;
    background: rgba(127, 127, 127, 0.1);
}

.nav-links a.active {
    color: #2563EB !important;
    background: rgba(59, 130, 246, 0.12);
    font-weight: 600;
    transform: translateY(-1px);
}

.nav-links a.active::after {
    transform: scaleX(1);
}

/* ===================================
   Animated Sky / Sun / Moon Theme Switch
   =================================== */
.theme-switch {
    position: relative;
    width: 68px;
    height: 34px;
    background: linear-gradient(to bottom, #4FB1E0, #78C7EB);
    border-radius: 50px;
    border: none;
    cursor: pointer;
    transition: all 0.5s cubic-bezier(0.23, 1, 0.32, 1);
    display: flex;
    align-items: center;
    padding: 3px;
    margin-left: 0.5rem;
    overflow: hidden;
    flex-shrink: 0;
    box-shadow: inset 0 2px 5px rgba(0, 0, 0, 0.12), 0 4px 10px rgba(0, 0, 0, 0.06);
}

.theme-switch::before {
    content: "";
    position: absolute;
    top: 34%;
    right: 11px;
    width: 17px;
    height: 5px;
    background: #fff;
    border-radius: 10px;
    box-shadow: -8px 8px 0 -1px #fff;
    transition: all 0.5s cubic-bezier(0.23, 1, 0.32, 1);
    opacity: 0.88;
}

[data-theme="dark"] .theme-switch {
    background: linear-gradient(to bottom, #1E1E2F, #12121F);
}

[data-theme="dark"] .theme-switch::before {
    transform: translate(40px, 30px);
    opacity: 0;
}

.switch-handle {
    width: 28px;
    height: 28px;
    background: #FFD54F;
    border-radius: 50%;
    position: relative;
    z-index: 5;
    transition: all 0.5s cubic-bezier(0.23, 1, 0.32, 1);
    box-shadow: 0 3px 8px rgba(245, 124, 0, 0.3), 0 0 14px rgba(255, 213, 79, 0.55), inset 0 -2px 5px rgba(0, 0, 0, 0.1);
    overflow: hidden;
}

.switch-handle::before {
    content: "";
    position: absolute;
    inset: 0;
    background: radial-gradient(circle at 30% 30%, rgba(255, 255, 255, 0.45) 0%, transparent 70%);
    opacity: 1;
    transition: opacity 0.3s ease;
}

[data-theme="dark"] .switch-handle {
    transform: translateX(34px);
    background: #E0E0E0;
    box-shadow: 0 3px 8px rgba(0, 0, 0, 0.35), 0 0 15px rgba(255, 255, 255, 0.12), inset -3px -3px 5px rgba(0, 0, 0, 0.22);
}

.switch-handle::after {
    content: "";
    position: absolute;
    top: 5px;
    left: 5px;
    width: 6px;
    height: 6px;
    background: rgba(0, 0, 0, 0.14);
    border-radius: 50%;
    box-shadow: 11px 13px 0 -1px rgba(0, 0, 0, 0.14), 15px 4px 0 -2px rgba(0, 0, 0, 0.11), 5px 19px 0 -2px rgba(0, 0, 0, 0.09);
    opacity: 0;
    transition: opacity 0.3s ease;
}

[data-theme="dark"] .switch-handle::after { opacity: 1; }
[data-theme="dark"] .switch-handle::before { opacity: 0; }

.theme-switch::after {
    content: "";
    position: absolute;
    top: 6px;
    left: 11px;
    width: 2px;
    height: 2px;
    background: #fff;
    border-radius: 50%;
    box-shadow: 8px 12px 0 #fff, 15px 18px 0 rgba(255, 255, 255, 0.7), 22px 6px 0 #fff, 3px 20px 0 rgba(255, 255, 255, 0.5);
    opacity: 0;
    transition: all 0.5s ease;
    transform: translateY(-20px);
}

[data-theme="dark"] .theme-switch::after {
    opacity: 0.85;
    transform: translateY(0);
}

/* ===================================
   Mobile Floating Tab Bar + Sheet
   =================================== */
.tab-bar {
    display: none;
    position: fixed;
    bottom: calc(0.85rem + env(safe-area-inset-bottom));
    left: 50%;
    transform: translateX(-50%);
    z-index: 9990;
    padding: 0.35rem;
    border-radius: 999px;
    gap: 0.15rem;
    align-items: center;
    width: min(94vw, 410px);
    justify-content: space-between;
}

.tab-item {
    position: relative;
    z-index: 2;
    flex: 1;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 0.18rem;
    padding: 0.45rem 0.25rem;
    border-radius: 999px;
    border: none;
    background: transparent;
    color: var(--color-text-secondary) !important;
    text-decoration: none !important;
    font-size: 0.66rem;
    font-weight: 500;
    cursor: pointer;
    transition: color 0.25s ease, background-color 0.25s ease;
}

.tab-item svg { width: 19px; height: 19px; }
.tab-item.active {
    color: var(--color-text-primary) !important;
    background: rgba(127, 127, 127, 0.16);
    font-weight: 600;
}

.tab-sheet {
    position: fixed;
    bottom: calc(5.2rem + env(safe-area-inset-bottom));
    left: 50%;
    transform: translateX(-50%);
    z-index: 9989;
    width: min(90vw, 340px);
    border-radius: 1.25rem;
    padding: 0.6rem;
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 0.35rem;
}

.tab-sheet[hidden] { display: none !important; }

.tab-sheet a {
    text-decoration: none !important;
    color: var(--color-text-primary) !important;
    font-size: 0.85rem;
    font-weight: 500;
    padding: 0.65rem 0.85rem;
    border-radius: 0.8rem;
    text-align: center;
    transition: background-color 0.2s ease;
}

.tab-sheet a:hover { background: rgba(127, 127, 127, 0.14); }

/* ===================================
   Layout & Section Headers
   =================================== */
.container {
    max-width: var(--max-width);
    margin: 0 auto;
    padding: 0 2rem;
}

.section {
    padding: 5.5rem 0;
    position: relative;
    scroll-margin-top: 72px;
    background: var(--color-bg);
}

.section-subtitle {
    text-align: center;
    color: var(--color-text-secondary);
    font-size: 0.98rem;
    margin: 0 0 0.45rem;
    font-weight: 400;
}

.section-title {
    text-align: center;
    font-size: clamp(2.1rem, 4.8vw, 3.1rem);
    font-weight: 600;
    margin: 0 0 2.75rem;
    line-height: 1.12;
    color: var(--color-text-primary);
    letter-spacing: -0.02em;
}

.section-title-live {
    margin-bottom: 0.75rem;
}

.live-pill-wrap {
    display: flex;
    justify-content: center;
    margin: 0 0 2.4rem;
}

.live-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.32rem 0.9rem;
    border-radius: 999px;
    font-size: 0.76rem;
    font-family: var(--font-mono);
    color: var(--color-text-secondary);
    background: var(--color-surface);
    border: 1px solid var(--color-border);
}

.live-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #10B981;
    box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.5);
    animation: livePulse 2s infinite;
}

@keyframes livePulse {
    0%   { box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.55); }
    70%  { box-shadow: 0 0 0 8px rgba(16, 185, 129, 0); }
    100% { box-shadow: 0 0 0 0 rgba(16, 185, 129, 0); }
}

/* Scroll Indicator */
.scroll-indicator {
    position: absolute;
    bottom: 1.75rem;
    right: 2.5rem;
    width: 36px;
    height: 36px;
    display: flex;
    align-items: center;
    justify-content: center;
    color: var(--color-text-secondary) !important;
    text-decoration: none !important;
    opacity: 0.6;
    transition: opacity 0.25s ease, transform 0.25s ease;
    animation: bounceDown 2.2s infinite;
}

.scroll-indicator:hover { opacity: 1; }
.scroll-indicator svg { width: 22px; height: 22px; }

@keyframes bounceDown {
    0%, 20%, 50%, 80%, 100% { transform: translateY(0); }
    40% { transform: translateY(6px); }
    60% { transform: translateY(3px); }
}

/* ===================================
   Hero Section
   =================================== */
.hero {
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 6.5rem 0 4rem;
    position: relative;
    overflow: hidden;
    background: var(--color-bg);
}

.hero-canvas {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 0;
    opacity: 0.72;
}

.hero > .container {
    position: relative;
    z-index: 1;
    width: 100%;
}

.hero-content {
    display: grid;
    grid-template-columns: minmax(260px, 0.9fr) minmax(0, 1.6fr);
    align-items: stretch;
    column-gap: clamp(1.5rem, 3vw, 2.5rem);
    row-gap: 1rem;
    max-width: 1040px;
    margin: 0 auto;
}

.profile-image-wrapper {
    flex-shrink: 0;
    justify-self: center;
    grid-column: 1;
    grid-row: 1;
}

.profile-image {
    width: clamp(240px, 22vw, 320px);
    height: clamp(240px, 22vw, 320px);
    border-radius: 50%;
    background-color: var(--color-surface);
    background-size: cover;
    background-position: center top;
    border: 3px solid var(--color-border);
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.1);
    overflow: hidden;
    display: flex;
    align-items: flex-end;
    justify-content: center;
}

.profile-image img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center top;
}

.hero-text {
    text-align: center;
    width: 100%;
    max-width: 680px;
    justify-self: center;
    align-self: stretch;
    grid-column: 2;
    grid-row: 1 / span 2;
    display: flex;
    flex-direction: column;
}

.hero-greeting {
    font-size: calc(1.4rem + 20px);
    color: var(--color-text-secondary);
    margin: 0 0 0.35rem;
    font-weight: 500;
}

.hero-name {
    font-size: calc(clamp(3rem, 5.4vw, 4.5rem) + 12px);
    font-weight: 600;
    margin: 0 0 0.6rem;
    color: var(--color-text-primary);
    letter-spacing: -0.025em;
    line-height: 1.1;
}

.hero-title {
    font-size: calc(clamp(1.8rem, 3.2vw, 2.6rem) + 20px);
    color: var(--color-text-secondary);
    font-weight: 400;
    margin: 0 0 1.15rem;
}

.hero-subtitle {
    font-size: calc(1.5rem + 20px);
    color: var(--color-text-primary);
    margin: 0 0 1.75rem;
    min-height: 1.75em;
    font-weight: 500;
}

.hero-typing-text {
    font-weight: 600;
    color: var(--color-text-primary);
}

.hero-typing-cursor {
    display: inline-block;
    margin-left: 2px;
    color: var(--color-text-secondary);
    animation: terminalBlink 0.8s step-end infinite;
}

.hero-buttons {
    display: flex;
    gap: 0.85rem;
    justify-content: center;
    flex-wrap: wrap;
    margin-top: auto;
    margin-bottom: 0;
    padding-top: 2rem;
}

.hero-buttons .btn {
    padding: 1rem 1.8rem;
    font-size: 1rem;
}

.btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 0.45rem;
    padding: 0.78rem 1.6rem;
    border-radius: 999px;
    font-weight: 500;
    font-size: 0.92rem;
    text-decoration: none !important;
    cursor: pointer;
    transition: transform 0.25s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.25s ease, background-color 0.25s ease, color 0.25s ease, border-color 0.25s ease;
}

.btn:hover { transform: translateY(-2.5px); }
.btn:active { transform: translateY(0); }

.btn-outline {
    border: 1.5px solid var(--color-border);
    color: var(--color-text-primary) !important;
    background: transparent;
}

.btn-outline:hover {
    background: var(--color-text-primary);
    color: var(--color-bg) !important;
    border-color: var(--color-text-primary);
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.12);
}

.btn-filled {
    background: var(--color-text-primary);
    color: var(--color-bg) !important;
    border: 1.5px solid var(--color-text-primary);
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.14);
}

.btn-filled:hover {
    background: transparent;
    color: var(--color-text-primary) !important;
}

.btn-sm {
    padding: 0.5rem 1.1rem;
    font-size: 0.84rem;
}

.hero-status {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 0.75rem;
    grid-column: 1;
    grid-row: 2;
    align-self: end;
    justify-self: center;
    max-width: calc(100vw - 2rem);
    padding: 0.62rem 1rem 0.62rem 0.78rem;
    border: 1px solid rgba(59, 130, 246, 0.38);
    border-radius: 999px;
    background: rgba(59, 130, 246, 0.1);
    color: #2563EB;
    font-size: 0.82rem;
    font-weight: 700;
    letter-spacing: 0.045em;
    text-align: center;
    text-transform: uppercase;
}

.hero-status-dot {
    flex: 0 0 10px;
    width: 10px;
    height: 10px;
    border-radius: 50%;
    background: #4ADE80;
    box-shadow: 0 0 0 6px rgba(74, 222, 128, 0.16), 0 0 12px rgba(74, 222, 128, 0.45);
    animation: heroStatusBlink 1.2s ease-in-out infinite;
}

@keyframes heroStatusBlink {
    0%, 100% {
        opacity: 1;
        box-shadow: 0 0 0 6px rgba(74, 222, 128, 0.16), 0 0 12px rgba(74, 222, 128, 0.45);
    }
    50% {
        opacity: 0.4;
        box-shadow: 0 0 0 3px rgba(74, 222, 128, 0.1), 0 0 4px rgba(74, 222, 128, 0.25);
    }
}

@media (prefers-reduced-motion: reduce) {
    .hero-status-dot { animation: none; }
}

:root[data-theme="dark"] .hero-status,
body[data-theme="dark"] .hero-status {
    color: #60A5FA;
    border-color: rgba(96, 165, 250, 0.38);
    background: rgba(59, 130, 246, 0.12);
}

/* Hero Stats Strip */
.hero-stats-bar {
    display: flex;
    justify-content: space-around;
    align-items: center;
    gap: 1.75rem;
    flex-wrap: nowrap;
    margin: 2.75rem auto 0;
    padding: 1.1rem 2.5rem;
    max-width: 960px;
    border-radius: 999px;
    background: var(--color-surface);
    border: 1px solid var(--color-border);
}

.hero-stat {
    display: flex;
    flex-direction: row;
    align-items: center;
    gap: 0.75rem;
    min-width: 0;
}

.hero-stat-num {
    font-size: 1.8rem;
    font-weight: 700;
    color: #3B82F6;
    line-height: 1.1;
    font-variant-numeric: tabular-nums;
}

.hero-stat-label {
    font-size: 0.9rem;
    color: var(--color-text-secondary);
    text-transform: uppercase;
    letter-spacing: 0.06em;
    margin-top: 0.2rem;
}

.hero-stat-div {
    width: 1px;
    height: 32px;
    background: var(--color-border);
}

/* ===================================
   About Section & macOS profile.json Card
   =================================== */
.about-content {
    position: relative;
    display: flex;
    gap: 3.5rem;
    align-items: center;
    flex-wrap: wrap;
    justify-content: center;
}

.about-image-wrapper {
    position: relative;
    display: flex;
    justify-content: center;
    align-items: center;
    width: 340px;
    min-height: 400px;
    flex-shrink: 0;
    transition: all 0.4s ease;
}

.about-creative-card {
    width: 100%;
    background: #181825;
    border-radius: 1rem;
    border: 1px solid rgba(255, 255, 255, 0.1);
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.24);
    overflow: hidden;
    transition: all 0.45s cubic-bezier(0.22, 1, 0.36, 1);
    color: #CDD6F4;
}

.about-creative-card.minimized {
    height: 44px;
    overflow: hidden;
    transform: translateY(150px) scale(0.92);
}

.about-creative-card.closed {
    transform: scale(0.05);
    opacity: 0;
    pointer-events: none;
}

.about-creative-card.fullscreen {
    position: fixed;
    top: 50%;
    left: 50%;
    width: min(680px, 92vw);
    transform: translate(-50%, -50%);
    z-index: 9995;
    box-shadow: 0 32px 100px rgba(0, 0, 0, 0.65);
}

.creative-card-header {
    display: flex;
    align-items: center;
    gap: 0.48rem;
    padding: 0.8rem 1rem;
    background: #11111B;
    border-bottom: 1px solid rgba(255, 255, 255, 0.07);
}

.card-dot {
    width: 13px;
    height: 13px;
    border-radius: 50%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    transition: transform 0.2s ease, filter 0.2s ease;
}

.card-dot:hover { transform: scale(1.18); filter: brightness(1.1); }
.card-dot.red { background: #FC5753; }
.card-dot.yellow { background: #FDBC40; }
.card-dot.green { background: #36C84B; }

.card-filename {
    margin-left: auto;
    font-family: var(--font-mono);
    font-size: 0.74rem;
    color: #9399B2;
}

.creative-card-body {
    padding: 1.25rem 1.35rem 1.45rem;
    font-family: var(--font-mono);
    font-size: 0.8rem;
    line-height: 1.72;
    outline: none;
    text-align: left;
}

.code-line { white-space: pre-wrap; word-break: break-word; }
.code-indent { padding-left: 1.25rem; }
.code-key { color: #89B4FA; }
.code-colon, .code-comma, .code-bracket { color: #9399B2; }
.code-string { color: #F9E2AF; }
.code-string.code-green { color: #A6E3A1; }
.code-number { color: #FAB387; }
.cursor-blink {
    color: #A6E3A1;
    animation: terminalBlink 1s step-end infinite;
    margin-left: 2px;
}

.card-restore-btn {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%) scale(0);
    width: 42px;
    height: 42px;
    background: #181825;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    border: 1px solid rgba(54, 200, 75, 0.5);
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.35);
    transition: all 0.35s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    opacity: 0;
    pointer-events: none;
}

.card-restore-btn.visible {
    transform: translate(-50%, -50%) scale(1);
    opacity: 1;
    pointer-events: auto;
}

.restore-dot {
    width: 14px;
    height: 14px;
    border-radius: 50%;
    background: #36C84B;
}

.about-details {
    flex: 1;
    min-width: 300px;
    display: flex;
    flex-direction: column;
    gap: 1.75rem;
}

.edu-split-card {
    border-radius: 1.15rem;
    border: 1.5px solid var(--color-border);
    background: var(--color-bg);
    overflow: hidden;
}

.edu-card-label {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.65rem 1.2rem;
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: var(--color-text-secondary);
    background: var(--color-surface);
    border-bottom: 1px solid var(--color-border);
}

.edu-split-row {
    display: flex;
    align-items: stretch;
    flex-wrap: wrap;
}

.edu-half {
    flex: 1;
    min-width: 240px;
    display: flex;
    align-items: center;
    gap: 1rem;
    padding: 1.25rem 1.35rem;
    text-decoration: none !important;
    color: inherit !important;
    transition: background-color 0.25s ease;
}

.edu-half:hover { background: var(--color-surface); }

.edu-monogram {
    width: 52px;
    height: 52px;
    border-radius: 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: var(--font-mono);
    font-weight: 700;
    font-size: 1rem;
    color: #fff;
    background: linear-gradient(135deg, #1E293B, #0F172A);
    flex-shrink: 0;
}

.edu-info { display: flex; flex-direction: column; gap: 0.2rem; }

.edu-badge {
    display: inline-block;
    align-self: flex-start;
    font-size: 0.7rem;
    font-weight: 600;
    padding: 0.16rem 0.6rem;
    border-radius: 999px;
    background: rgba(59, 130, 246, 0.12);
    color: #2563EB;
}

[data-theme="dark"] .edu-badge {
    background: rgba(96, 165, 250, 0.16);
    color: #93C5FD;
}

.edu-name {
    font-size: 1.05rem;
    font-weight: 600;
    margin: 0.1rem 0 0;
    color: var(--color-text-primary);
}

.edu-detail {
    font-size: 0.84rem;
    color: var(--color-text-secondary);
    margin: 0;
}

.about-text p {
    color: var(--color-text-secondary);
    line-height: 1.85;
    font-size: 0.98rem;
    margin: 0;
}

/* ===================================
   Skills Section
   =================================== */
.skills-container {
    display: flex;
    flex-direction: column;
    gap: 3rem;
}

.skill-category {
    display: flex;
    flex-direction: column;
    gap: 1.25rem;
}

.category-title {
    font-size: 1.05rem;
    font-weight: 600;
    color: var(--color-text-primary);
    text-align: left;
    padding-left: 0.9rem;
    border-left: 3px solid var(--color-text-primary);
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin: 0;
}

.skills-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
    gap: 1.15rem;
    width: 100%;
}

.skill-item {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 0.75rem;
    padding: 1.35rem 1rem;
    background: var(--color-bg);
    border: 1.5px solid var(--color-border);
    border-radius: 1rem;
    transition: transform 0.28s ease, box-shadow 0.28s ease, border-color 0.28s ease;
    text-align: center;
}

[data-theme="dark"] .skill-item {
    background: var(--color-surface);
}

.skill-item:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 28px rgba(0, 0, 0, 0.09);
    border-color: var(--color-text-primary);
}

.skill-logo {
    width: 36px;
    height: 36px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.skill-logo img, .skill-logo svg {
    width: 34px;
    height: 34px;
    object-fit: contain;
}

.skill-item span {
    font-size: 0.84rem;
    font-weight: 500;
    color: var(--color-text-primary);
    line-height: 1.3;
}

/* ===================================
   Experience Section — Premium Cards
   =================================== */
.exp-cards-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
    gap: 2rem;
}

.exp-card {
    border-radius: 1.25rem;
    overflow: hidden;
    background: var(--color-bg);
    border: 1px solid var(--color-border);
    box-shadow: 0 4px 24px rgba(0, 0, 0, 0.06);
    transition: transform 0.35s cubic-bezier(0.2, 0, 0, 1), box-shadow 0.35s ease;
    display: flex;
    flex-direction: column;
}

[data-theme="dark"] .exp-card { background: var(--color-surface); }

.exp-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.13);
}

.exp-card-header {
    padding: 1.75rem 1.75rem 1.5rem;
    color: #fff;
    position: relative;
}

.exp-header-emerald { background: linear-gradient(135deg, #065F46 0%, #0F766E 60%, #10B981 100%); }
.exp-header-slate   { background: linear-gradient(135deg, #1E293B 0%, #334155 60%, #475569 100%); }
.exp-header-indigo  { background: linear-gradient(135deg, #312E81 0%, #4F46E5 100%); }

.exp-header-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1.15rem;
}

.exp-badge {
    font-size: 0.72rem;
    font-weight: 600;
    padding: 0.25rem 0.7rem;
    border-radius: 999px;
    font-family: var(--font-mono);
    background: rgba(255, 255, 255, 0.18);
    backdrop-filter: blur(6px);
}

.exp-year {
    font-family: var(--font-mono);
    font-size: 0.8rem;
    opacity: 0.8;
}

.exp-company-logo {
    width: 48px;
    height: 48px;
    border-radius: 12px;
    background: rgba(255, 255, 255, 0.95);
    color: #0F172A;
    font-family: var(--font-mono);
    font-weight: 800;
    font-size: 1rem;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 0.9rem;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.exp-role {
    font-size: 1.3rem;
    font-weight: 700;
    margin: 0 0 0.25rem;
    color: #fff;
}

.exp-company-name {
    display: block;
    font-size: 0.95rem;
    font-weight: 500;
    opacity: 0.95;
}

.exp-company-sub {
    display: block;
    font-size: 0.8rem;
    opacity: 0.75;
    margin-top: 0.15rem;
}

.exp-card-body {
    padding: 1.5rem 1.75rem 1.75rem;
    display: flex;
    flex-direction: column;
    gap: 1.25rem;
    flex: 1;
}

.exp-stats {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0.85rem 1rem;
    border-radius: 0.85rem;
    background: var(--color-surface);
    border: 1px solid var(--color-border);
}

[data-theme="dark"] .exp-stats { background: rgba(255, 255, 255, 0.03); }

.exp-stat {
    display: flex;
    flex-direction: column;
    align-items: center;
    flex: 1;
}

.exp-stat-value {
    font-size: 0.9rem;
    font-weight: 700;
    color: var(--color-text-primary);
}

.exp-stat-label {
    font-size: 0.68rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--color-text-secondary);
}

.exp-stat-divider {
    width: 1px;
    height: 24px;
    background: var(--color-border);
}

.exp-bullets {
    margin: 0;
    padding-left: 1.15rem;
    color: var(--color-text-secondary);
    font-size: 0.9rem;
    line-height: 1.7;
    display: flex;
    flex-direction: column;
    gap: 0.45rem;
}

.chip-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.45rem;
    margin-top: auto;
}

.chip {
    font-size: 0.74rem;
    font-weight: 500;
    font-family: var(--font-mono);
    padding: 0.28rem 0.7rem;
    border-radius: 999px;
    background: var(--color-surface);
    border: 1px solid var(--color-border);
    color: var(--color-text-secondary);
}

/* ===================================
   Projects Section — 3 Column Grid (Live GitHub)
   =================================== */
.projects-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 1.75rem;
    width: 100%;
}

.project-card {
    border-radius: 1.25rem;
    overflow: hidden;
    background: var(--color-bg);
    border: 1px solid var(--color-border);
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.05);
    transition: transform 0.35s cubic-bezier(0.2, 0, 0, 1), box-shadow 0.35s ease;
    display: flex;
    flex-direction: column;
    will-change: transform;
}

[data-theme="dark"] .project-card { background: var(--color-surface); }

.project-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 18px 44px rgba(0, 0, 0, 0.12);
}

.project-header {
    padding: 2rem 1.5rem 1.65rem;
    color: #fff;
    position: relative;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    min-height: 176px;
}

.project-header::before {
    content: '';
    position: absolute;
    inset: 0;
    background-image:
        linear-gradient(rgba(255, 255, 255, 0.04) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255, 255, 255, 0.04) 1px, transparent 1px);
    background-size: 20px 20px;
    pointer-events: none;
}

.proj-grad-0 { background: linear-gradient(135deg, #00B4DB 0%, #0083B0 100%); }
.proj-grad-1 { background: linear-gradient(135deg, #7C3AED 0%, #06B6D4 100%); }
.proj-grad-2 { background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%); }
.proj-grad-3 { background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%); }
.proj-grad-4 { background: linear-gradient(135deg, #FF4B2B 0%, #FF416C 100%); }
.proj-grad-5 { background: linear-gradient(135deg, #7c2d12 0%, #ea580c 55%, #f59e0b 100%); }

.project-id {
    font-family: var(--font-mono);
    font-size: 0.78rem;
    color: #fff;
    background: rgba(255, 255, 255, 0.22);
    padding: 0.22rem 0.65rem;
    border-radius: 6px;
    position: absolute;
    top: 1.15rem;
    right: 1.15rem;
    backdrop-filter: blur(8px);
}

.project-icon {
    width: 46px;
    height: 46px;
    border-radius: 12px;
    background: rgba(255, 255, 255, 0.16);
    border: 1px solid rgba(255, 255, 255, 0.25);
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 0.85rem;
    position: relative;
    z-index: 1;
}

.project-icon svg { width: 22px; height: 22px; }

.project-name {
    font-size: 1.2rem;
    font-weight: 700;
    margin: 0;
    position: relative;
    z-index: 1;
    color: #fff;
}

.project-role-pill {
    margin-top: 0.45rem;
    font-size: 0.7rem;
    font-family: var(--font-mono);
    padding: 0.18rem 0.65rem;
    border-radius: 999px;
    background: rgba(0, 0, 0, 0.25);
    color: rgba(255, 255, 255, 0.92);
    position: relative;
    z-index: 1;
}

.project-card-body {
    padding: 1.4rem 1.5rem 1.55rem;
    display: flex;
    flex-direction: column;
    gap: 1rem;
    flex: 1;
}

.project-description {
    font-size: 0.88rem;
    color: var(--color-text-secondary);
    line-height: 1.68;
    margin: 0;
}

.project-buttons {
    display: flex;
    gap: 0.65rem;
    flex-wrap: wrap;
    margin-top: auto;
    padding-top: 0.35rem;
}

/* ===================================
   More Projects — Expandable Cards
   =================================== */
.github-repos {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(min(420px, 100%), 1fr));
    align-items: start;
    gap: 1rem;
    max-width: 1040px;
    margin: 0 auto;
}

.repo-expand-item {
    min-width: 0;
    border: 1px solid var(--color-border);
    border-radius: 1.1rem;
    background: var(--color-bg);
    overflow: hidden;
    transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease;
}

[data-theme="dark"] .repo-expand-item {
    background: linear-gradient(145deg, rgba(96, 165, 250, 0.06), var(--color-surface) 55%);
}

.repo-expand-item:hover {
    transform: translateY(-2px);
    border-color: rgba(59, 130, 246, 0.5);
    box-shadow: 0 14px 34px rgba(37, 99, 235, 0.12);
}

.repo-title-bar {
    width: 100%;
    display: grid;
    grid-template-columns: 2.25rem minmax(0, 1fr) auto;
    align-items: center;
    gap: 0.9rem;
    padding: 1rem 1.15rem;
    border: 0;
    background: transparent;
    color: var(--color-text-primary);
    font-family: var(--font-primary);
    text-align: left;
    cursor: pointer;
}

.repo-title-bar:focus-visible {
    outline: 3px solid #60A5FA;
    outline-offset: -3px;
}

.repo-num {
    width: 2.25rem;
    height: 2.25rem;
    display: grid;
    place-items: center;
    border-radius: 0.75rem;
    background: rgba(59, 130, 246, 0.12);
    color: #3B82F6;
    font-family: var(--font-mono);
    font-size: 0.78rem;
    font-weight: 700;
}

.repo-name-mini {
    min-width: 0;
    color: var(--color-text-primary);
    font-size: 1rem;
    font-weight: 700;
    line-height: 1.4;
    overflow-wrap: anywhere;
}

.repo-toggle {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    color: var(--color-text-secondary);
    font-size: 0.76rem;
    font-weight: 600;
    white-space: nowrap;
}

.repo-toggle-icon {
    width: 1.5rem;
    height: 1.5rem;
    padding: 0.28rem;
    border-radius: 50%;
    background: rgba(59, 130, 246, 0.1);
    color: #3B82F6;
    transition: transform 0.25s ease;
}

.repo-toggle-close { display: none; }

.repo-expand-item.expanded .repo-toggle-open { display: none; }
.repo-expand-item.expanded .repo-toggle-close { display: inline; }

.repo-expand-item.expanded .repo-toggle-icon {
    transform: rotate(180deg);
}

.repo-expand-content {
    max-height: 0;
    overflow: hidden;
    opacity: 0;
    visibility: hidden;
    pointer-events: none;
    transition: max-height 0.35s ease, opacity 0.2s ease, visibility 0s linear 0.35s;
}

.repo-expand-item.expanded .repo-expand-content {
    max-height: 900px;
    opacity: 1;
    visibility: visible;
    pointer-events: auto;
    border-top: 1px solid var(--color-border);
    transition-delay: 0s;
}

.repo-content-inner {
    padding: 1.1rem 1.15rem 1.2rem;
}

.repo-description-mini {
    font-size: 0.9rem;
    color: var(--color-text-secondary);
    line-height: 1.65;
    margin: 0 0 1rem;
}

.repo-meta-mini {
    display: flex;
    flex-direction: column;
    gap: 1rem;
}

.repo-tech-block { display: grid; gap: 0.5rem; }

.repo-tech-label {
    color: var(--color-text-secondary);
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}

.repo-tech-list,
.repo-actions {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.5rem;
}

.repo-tech-chip {
    padding: 0.3rem 0.6rem;
    border: 1px solid var(--color-border);
    border-radius: 999px;
    background: var(--color-bg);
    color: var(--color-text-secondary);
    font-family: var(--font-mono);
    font-size: 0.72rem;
}

.repo-link-mini {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 0.35rem;
    padding: 0.52rem 0.8rem;
    border: 1px solid var(--color-border);
    border-radius: 0.7rem;
    background: var(--color-bg);
    color: var(--color-text-primary) !important;
    font-size: 0.8rem;
    font-weight: 600;
    text-decoration: none !important;
    transition: transform 0.2s ease, border-color 0.2s ease, background 0.2s ease;
}

.repo-link-mini:hover {
    transform: translateY(-1px);
    border-color: #3B82F6;
}

.repo-link-primary {
    border-color: #3B82F6;
    background: #3B82F6;
    color: #FFFFFF !important;
}

.repo-link-primary:hover {
    border-color: #2563EB;
    background: #2563EB;
}

@media (prefers-reduced-motion: reduce) {
    .repo-expand-item, .repo-toggle-icon, .repo-expand-content, .repo-link-mini {
        transition: none;
    }
}

.more-projects-footer {
    text-align: center;
    margin-top: 1.75rem;
}

.more-projects-all {
    font-family: var(--font-mono);
    font-size: 0.88rem;
    color: var(--color-text-primary) !important;
    text-decoration: none !important;
    border-bottom: 1.5px solid var(--color-border);
    padding-bottom: 0.2rem;
}

.more-projects-all:hover { border-color: var(--color-text-primary); }

/* ===================================
   Certifications Section (Live GitHub)
   =================================== */
.certs-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(330px, 1fr));
    gap: 1.75rem;
}

.cert-card {
    border-radius: 1.25rem;
    overflow: hidden;
    background: var(--color-bg);
    border: 1px solid var(--color-border);
    box-shadow: 0 4px 24px rgba(0, 0, 0, 0.06);
    transition: transform 0.35s ease, box-shadow 0.35s ease;
    display: flex;
    flex-direction: column;
}

[data-theme="dark"] .cert-card { background: var(--color-surface); }

.cert-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.12);
}

.cert-card-header {
    padding: 1.5rem 1.65rem;
    display: flex;
    align-items: center;
    gap: 1.1rem;
    position: relative;
    min-height: 102px;
    color: #fff;
}

.cert-header-blue    { background: linear-gradient(135deg, #00589B 0%, #0070D2 100%); }
.cert-header-cyan    { background: linear-gradient(135deg, #0E7490 0%, #06B6D4 100%); }
.cert-header-indigo  { background: linear-gradient(135deg, #1E1E2E 0%, #4338CA 100%); }
.cert-header-crimson { background: linear-gradient(135deg, #7F1D1D 0%, #DC2626 100%); }
.cert-header-emerald { background: linear-gradient(135deg, #065F46 0%, #10B981 100%); }
.cert-header-amber   { background: linear-gradient(135deg, #92400E 0%, #F59E0B 100%); }
.cert-header-slate   { background: linear-gradient(135deg, #1E293B 0%, #334155 100%); }

.cert-badge {
    width: 56px;
    height: 56px;
    border-radius: 50%;
    background: #fff;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.12);
}

.cert-header-text {
    display: flex;
    flex-direction: column;
    gap: 0.2rem;
    min-width: 0;
    padding-right: 4.5rem;
}

.cert-issuer {
    font-size: 0.92rem;
    font-weight: 700;
    color: #fff;
}

.cert-type {
    font-size: 0.72rem;
    color: rgba(255, 255, 255, 0.75);
    font-family: var(--font-mono);
}

.cert-ribbon {
    position: absolute;
    top: 1.15rem;
    right: 1.15rem;
    background: #F9E2AF;
    color: #5C4300;
    font-size: 0.6rem;
    font-weight: 800;
    letter-spacing: 0.12em;
    padding: 0.25rem 0.6rem;
    border-radius: 4px;
    font-family: var(--font-mono);
    text-transform: uppercase;
}

.cert-card-body {
    padding: 1.45rem 1.65rem 1.65rem;
    display: flex;
    flex-direction: column;
    gap: 1.1rem;
    flex: 1;
}

.cert-title {
    font-size: 1.1rem;
    font-weight: 700;
    color: var(--color-text-primary);
    margin: 0;
    line-height: 1.4;
}

.cert-meta {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 0.75rem;
    padding: 0.85rem 1rem;
    background: var(--color-surface);
    border-radius: 0.75rem;
    border: 1px solid var(--color-border);
}

[data-theme="dark"] .cert-meta { background: rgba(255, 255, 255, 0.03); }

.cert-meta-item { display: flex; flex-direction: column; gap: 0.15rem; }
.cert-meta-label {
    font-size: 0.65rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--color-text-secondary);
}
.cert-meta-value {
    font-size: 0.82rem;
    font-weight: 600;
    color: var(--color-text-primary);
}

.cert-btn-group {
    display: flex;
    gap: 0.65rem;
    margin-top: auto;
    flex-wrap: wrap;
}

.cert-btn {
    flex: 1;
    min-width: 120px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 0.45rem;
    padding: 0.62rem 1rem;
    border-radius: 0.7rem;
    font-size: 0.82rem;
    font-weight: 600;
    cursor: pointer;
    text-decoration: none !important;
    transition: transform 0.2s ease, opacity 0.2s ease, background-color 0.2s ease;
    border: 1.5px solid var(--color-text-primary);
    background: var(--color-text-primary);
    color: var(--color-bg) !important;
}

.cert-btn:hover { transform: translateY(-2px); opacity: 0.9; }

.cert-btn-verify {
    background: transparent;
    color: var(--color-text-primary) !important;
    border-color: var(--color-border);
}

.cert-btn-verify:hover {
    border-color: var(--color-text-primary);
}

/* ===================================
   Achievements Board
   =================================== */
.ach-board {
    display: flex;
    flex-direction: column;
    gap: 2.5rem;
}

.ach-group-title {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    font-size: 1rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--color-text-primary);
    margin: 0 0 1.25rem;
}

.ach-group-title span {
    font-family: var(--font-mono);
    font-size: 0.82rem;
    color: var(--color-text-secondary);
}

.ach-grid {
    list-style: none;
    padding: 0;
    margin: 0;
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
    gap: 1.35rem;
}

.ach-item {
    border-radius: 1.15rem;
    border: 1px solid var(--color-border);
    background: var(--color-bg);
    padding: 1.45rem;
    transition: transform 0.28s ease, border-color 0.28s ease, box-shadow 0.28s ease;
}

[data-theme="dark"] .ach-item { background: var(--color-surface); }

.ach-item:hover {
    transform: translateY(-4px);
    border-color: var(--color-text-primary);
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.08);
}

.ach-meta {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.65rem;
    font-family: var(--font-mono);
    font-size: 0.72rem;
}

.ach-label {
    padding: 0.2rem 0.6rem;
    border-radius: 999px;
    background: var(--color-surface);
    border: 1px solid var(--color-border);
    color: var(--color-text-primary);
    font-weight: 600;
}

.ach-date { color: var(--color-text-secondary); }

.ach-title {
    font-size: 1.05rem;
    font-weight: 600;
    margin: 0 0 0.25rem;
    color: var(--color-text-primary);
}

.ach-org {
    font-size: 0.82rem;
    font-weight: 500;
    color: var(--color-text-secondary);
    margin: 0 0 0.55rem;
}

.ach-text {
    font-size: 0.88rem;
    color: var(--color-text-secondary);
    line-height: 1.65;
    margin: 0;
}

/* ===================================
   Currently Building Section
   =================================== */
.building-subtitle {
    text-align: center;
    color: var(--color-text-secondary);
    margin: -1.6rem auto 2.5rem;
    font-size: 0.98rem;
    max-width: 600px;
}

.building-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(min(340px, 100%), 1fr));
    gap: 1.75rem;
}

.building-card {
    background: var(--color-bg);
    border: 1px solid var(--color-border);
    border-radius: 1.25rem;
    padding: 1.75rem;
    display: flex;
    flex-direction: column;
    gap: 0.9rem;
    transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s ease;
}

[data-theme="dark"] .building-card { background: var(--color-surface); }

.building-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 16px 40px rgba(0, 0, 0, 0.1);
    border-color: var(--color-text-primary);
}

.building-card-top {
    display: flex;
    align-items: center;
    gap: 0.55rem;
}

.building-pulse {
    width: 9px;
    height: 9px;
    border-radius: 50%;
    background: #10B981;
    animation: livePulse 2s infinite;
}

.building-status {
    font-family: var(--font-mono);
    font-size: 0.74rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #10B981;
}

.building-name {
    font-size: 1.2rem;
    font-weight: 700;
    color: var(--color-text-primary);
    margin: 0;
}

.building-desc {
    font-size: 0.9rem;
    color: var(--color-text-secondary);
    line-height: 1.68;
    margin: 0;
}

.building-gh-link {
    margin-top: 0.35rem;
    align-self: flex-start;
    font-family: var(--font-mono);
    font-size: 0.82rem;
    font-weight: 600;
    color: var(--color-text-primary) !important;
    text-decoration: none !important;
    border-bottom: 1.5px solid var(--color-border);
    padding-bottom: 2px;
}

.building-gh-link:hover { border-color: var(--color-text-primary); }

/* ===================================
   Contact Bar & Quick Message Form
   =================================== */
.contact-bar {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto 2.5rem;
    border: 1.5px solid var(--color-border);
    border-radius: 999px;
    overflow: hidden;
    background: var(--color-bg);
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.05);
}

[data-theme="dark"] .contact-bar { background: var(--color-surface); }

.contact-bar-wrap {
    display: flex;
    justify-content: center;
}

.contact-segment {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 78px;
    height: 62px;
    border: none;
    border-right: 1px solid var(--color-border);
    background: transparent;
    cursor: pointer;
    text-decoration: none !important;
    transition: background-color 0.25s ease, transform 0.25s ease;
}

.contact-segment:last-child { border-right: none; }
.contact-segment:hover { background: var(--color-surface); }
.contact-segment:hover .brand-icon { transform: scale(1.15); }
.brand-icon { width: 25px; height: 25px; transition: transform 0.25s ease; }

.quick-message-wrap {
    max-width: 680px;
    margin: 0 auto;
}

.quick-form {
    background: var(--color-bg);
    border: 1.5px solid var(--color-border);
    border-radius: 1.5rem;
    padding: 2.25rem;
    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.05);
}

[data-theme="dark"] .quick-form { background: var(--color-surface); }

.form-header-info {
    display: flex;
    justify-content: center;
    align-items: center;
    flex-wrap: wrap;
    gap: 1rem;
    margin-bottom: 1.85rem;
    padding: 0.55rem 1.2rem;
    background: var(--color-surface);
    border-radius: 999px;
    border: 1px solid var(--color-border);
}

[data-theme="dark"] .form-header-info { background: var(--color-bg); }

.form-header-info .info-item {
    font-size: 0.76rem;
    font-weight: 500;
    color: var(--color-text-secondary);
    display: flex;
    align-items: center;
    gap: 0.45rem;
}

.info-divider {
    width: 4px;
    height: 4px;
    background: var(--color-border);
    border-radius: 50%;
}

.form-row {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 1rem;
}

.form-group {
    display: flex;
    flex-direction: column;
    gap: 0.4rem;
    margin-bottom: 1.1rem;
}

.form-group label {
    font-size: 0.82rem;
    font-weight: 600;
    color: var(--color-text-primary);
}

.form-group input,
.form-group textarea {
    width: 100%;
    padding: 0.82rem 1rem;
    border-radius: 0.8rem;
    border: 1.5px solid var(--color-border);
    background: var(--color-bg);
    color: var(--color-text-primary);
    font-family: var(--font-primary);
    font-size: 0.92rem;
    outline: none;
    transition: border-color 0.25s ease, box-shadow 0.25s ease;
}

.form-group input:focus,
.form-group textarea:focus {
    border-color: var(--color-text-primary);
    box-shadow: 0 0 0 3px rgba(127, 127, 127, 0.14);
}

.btn-submit {
    width: 100%;
    margin-top: 0.4rem;
    padding: 0.95rem 1.75rem;
    font-weight: 600;
    font-size: 0.95rem;
}

.btn-submit.sent {
    background: #10B981 !important;
    border-color: #10B981 !important;
    color: #fff !important;
}

.btn-icon-send {
    width: 16px;
    height: 16px;
    transition: transform 0.35s ease;
}

.btn-submit:hover .btn-icon-send {
    transform: translate(3px, -3px);
}

.form-status {
    margin-top: 1rem;
    padding: 0.8rem 1rem;
    border-radius: 0.75rem;
    font-size: 0.86rem;
    text-align: center;
    display: none;
}

.form-status.success {
    display: block;
    background: rgba(16, 185, 129, 0.12);
    color: #10B981;
    border: 1px solid rgba(16, 185, 129, 0.35);
}

.form-status.error {
    display: block;
    background: rgba(239, 68, 68, 0.12);
    color: #EF4444;
    border: 1px solid rgba(239, 68, 68, 0.35);
}

/* ===================================
   Modals (Email + Certificate PDF Viewer)
   =================================== */
.modal-overlay {
    display: none;
    position: fixed;
    inset: 0;
    background: rgba(0, 0, 0, 0.72);
    backdrop-filter: blur(6px);
    z-index: 9999;
    align-items: center;
    justify-content: center;
    padding: 1rem;
}

.modal-overlay.open { display: flex; }

.email-modal-box {
    background: var(--color-bg);
    border: 1px solid var(--color-border);
    border-radius: 1.5rem;
    padding: 2.25rem 2rem;
    width: min(420px, 94vw);
    text-align: center;
    box-shadow: 0 28px 80px rgba(0, 0, 0, 0.4);
}

[data-theme="dark"] .email-modal-box { background: var(--color-surface); }

.email-modal-icon {
    width: 68px;
    height: 68px;
    border-radius: 50%;
    margin: 0 auto 1rem;
    background: rgba(234, 67, 53, 0.1);
    display: flex;
    align-items: center;
    justify-content: center;
}

.email-modal-label {
    font-size: 0.78rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--color-text-secondary);
    margin: 0 0 0.3rem;
}

.email-modal-address {
    font-family: var(--font-mono);
    font-size: 1rem;
    font-weight: 600;
    color: var(--color-text-primary);
    margin: 0 0 1.4rem;
    word-break: break-all;
}

.email-modal-actions {
    display: flex;
    gap: 0.65rem;
    justify-content: center;
    flex-wrap: wrap;
}

.email-modal-hint {
    min-height: 1.25rem;
    font-size: 0.8rem;
    color: #10B981;
    margin: 0.85rem 0 0.35rem;
}

.modal-close-text {
    background: transparent;
    border: 1px solid var(--color-border);
    color: var(--color-text-secondary);
    padding: 0.45rem 1.1rem;
    border-radius: 999px;
    font-size: 0.8rem;
    cursor: pointer;
}

.modal-close-text:hover {
    color: var(--color-text-primary);
    border-color: var(--color-text-primary);
}

/* Certificate PDF Viewer Modal */
.cert-modal-box {
    background: var(--color-bg);
    border: 1px solid var(--color-border);
    border-radius: 1.25rem;
    width: min(920px, 95vw);
    height: min(720px, 90vh);
    display: flex;
    flex-direction: column;
    overflow: hidden;
    box-shadow: 0 32px 100px rgba(0, 0, 0, 0.65);
}

[data-theme="dark"] .cert-modal-box { background: var(--color-surface); }

.cert-modal-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0.9rem 1.25rem;
    border-bottom: 1px solid var(--color-border);
    gap: 1rem;
}

.cert-modal-title {
    font-weight: 600;
    font-size: 0.95rem;
    color: var(--color-text-primary);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.cert-modal-close {
    width: 34px;
    height: 34px;
    border-radius: 50%;
    border: 1px solid var(--color-border);
    background: transparent;
    color: var(--color-text-primary);
    cursor: pointer;
    font-size: 1rem;
    flex-shrink: 0;
}

.cert-modal-body {
    flex: 1;
    position: relative;
    overflow: hidden;
}

.cert-modal-body iframe {
    width: 100%;
    height: 100%;
    border: none;
    display: block;
}

.cert-modal-loading {
    position: absolute;
    inset: 0;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 0.7rem;
    color: var(--color-text-secondary);
    font-size: 0.9rem;
}

/* ===================================
   Footer
   =================================== */
.portfolio-footer {
    border-top: 1px solid var(--color-border);
    padding: 2.5rem 2rem;
    text-align: center;
    background: var(--color-bg);
    color: var(--color-text-secondary);
    font-size: 0.85rem;
}

.footer-nav {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 1.5rem;
    margin-bottom: 1rem;
}

.footer-nav a {
    color: var(--color-text-secondary) !important;
    text-decoration: none !important;
    font-size: 0.86rem;
}

.footer-nav a:hover { color: var(--color-text-primary) !important; }

/* ===================================
   Scroll Reveal
   =================================== */
body.js-ready .reveal-item {
    opacity: 0;
    transform: translateY(24px);
    transition: opacity 0.65s cubic-bezier(0.16, 1, 0.3, 1), transform 0.65s cubic-bezier(0.16, 1, 0.3, 1);
}

.reveal-item.revealed {
    opacity: 1 !important;
    transform: translateY(0) !important;
}

/* ===================================
   Responsive Breakpoints
   =================================== */
@media (max-width: 1024px) {
    .projects-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}

@media (max-width: 900px) {
    .nav-links { display: none; }
    .tab-bar { display: flex; }
    .scroll-indicator { display: none; }
    .hero { min-height: auto; padding: 6.25rem 0 3.5rem; }
    .hero-content { display: flex; flex-direction: column; align-items: center; gap: 1.5rem; }
    .profile-image-wrapper { order: 1; }
    .hero-status { order: 2; align-self: center; margin-top: -0.5rem; }
    .hero-text { order: 3; display: block; }
    .hero-buttons { margin-top: 0; margin-bottom: 1.6rem; padding-top: 0; }
    .hero-stats-bar { flex-wrap: wrap; }
    .hero-stat { flex-direction: column; }
    .profile-image { width: 220px; height: 220px; }
    .section { padding: 4rem 0; }
    .portfolio-footer { padding-bottom: 6.5rem; }
}

@media (max-width: 680px) {
    .container { padding: 0 1.15rem; }
    .projects-grid { grid-template-columns: 1fr; }
    .exp-cards-grid { grid-template-columns: 1fr; }
    .certs-grid { grid-template-columns: 1fr; }
    .form-row { grid-template-columns: 1fr; }
    .skills-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0.75rem; }
    .hero-stats-bar { border-radius: 1.25rem; gap: 1rem; padding: 1rem; }
    .hero-stat-div { display: none; }
    .about-image-wrapper { width: 100%; max-width: 340px; min-height: auto; }
    .quick-form { padding: 1.5rem 1.2rem; }
    .contact-segment { width: 64px; height: 54px; }
}
</style>
"""
