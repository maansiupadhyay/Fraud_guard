"""CSS styles module — Dark desaturated theme with blue accents."""

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

/* ── Reset & Global — dark bg that desaturates as it goes down ── */
.stApp {
    font-family: 'Inter', sans-serif !important;
    background: linear-gradient(180deg,
        hsl(220, 18%, 12%) 0%,
        hsl(220, 12%, 10%) 30%,
        hsl(220, 8%, 8%) 60%,
        hsl(220, 4%, 7%) 100%) !important;
    color: #c8cdd5 !important;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, hsl(220, 22%, 9%) 0%, hsl(220, 10%, 6%) 100%) !important;
    border-right: 1px solid rgba(100,120,150,0.12);
}
[data-testid="stSidebar"] * { color: #8a919c !important; }
[data-testid="stSidebar"] .stRadio label:hover { color: #b0bac8 !important; }
[data-testid="stSidebar"] .stRadio [data-checked="true"] + label { color: #dce1e8 !important; }

/* ── Animated header ── */
.fg-header {
    background: linear-gradient(135deg, hsl(220, 20%, 10%) 0%, hsl(215, 28%, 16%) 50%, hsl(218, 35%, 20%) 100%);
    border-radius: 20px; padding: 2.2rem 2rem; margin-bottom: 1.8rem;
    border: 1px solid rgba(100,130,180,0.1);
    text-align: center; position: relative; overflow: hidden;
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
}
.fg-header::before {
    content: ''; position: absolute; top: -50%; left: -50%;
    width: 200%; height: 200%;
    background: radial-gradient(circle at 30% 50%, rgba(80,120,180,0.06) 0%, transparent 50%),
                radial-gradient(circle at 70% 50%, rgba(100,140,200,0.04) 0%, transparent 50%);
    animation: pulse-bg 6s ease-in-out infinite;
}
@keyframes pulse-bg {
    0%, 100% { opacity: 0.5; transform: scale(1); }
    50% { opacity: 1; transform: scale(1.05); }
}
.fg-header h1 {
    color: #e2e6ec; font-size: 2rem; font-weight: 800;
    margin: 0 0 0.3rem 0; letter-spacing: -0.5px; position: relative; z-index: 1;
}
.fg-header p {
    color: rgba(200,210,225,0.45); font-size: 0.88rem;
    margin: 0; position: relative; z-index: 1;
}

/* ── Stat cards ── */
.stat-card {
    background: hsl(220, 14%, 13%); border-radius: 16px; padding: 1.4rem 1.2rem;
    border: 1px solid rgba(100,120,150,0.1); text-align: center;
    box-shadow: 0 2px 12px rgba(0,0,0,0.15);
    transition: transform 0.2s, box-shadow 0.2s;
}
.stat-card:hover {
    transform: translateY(-3px); box-shadow: 0 8px 24px rgba(0,0,0,0.25);
}
.stat-card .stat-value {
    font-size: 2rem; font-weight: 800; margin: 0;
    background: linear-gradient(135deg, #7da0cc, #a3bfe0);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}
.stat-card .stat-label {
    font-size: 0.72rem; color: #5a6370; text-transform: uppercase;
    letter-spacing: 1.5px; margin: 0.3rem 0 0 0; font-weight: 600;
}

/* ── Glass card ── */
.glass-card {
    background: rgba(255,255,255,0.03); backdrop-filter: blur(12px);
    border-radius: 16px; padding: 1.5rem; margin: 0.8rem 0;
    border: 1px solid rgba(100,120,150,0.1);
    box-shadow: 0 4px 16px rgba(0,0,0,0.12);
    transition: transform 0.2s, box-shadow 0.2s;
}
.glass-card:hover {
    transform: translateY(-2px); box-shadow: 0 8px 24px rgba(0,0,0,0.2);
}

/* ── Decision badges ── */
.decision-badge {
    border-radius: 16px; padding: 1.6rem; text-align: center;
    font-weight: 800; font-size: 1.6rem; letter-spacing: 2px;
    margin: 0.5rem 0; animation: fade-in 0.5s ease-out;
}
@keyframes fade-in {
    from { opacity: 0; transform: scale(0.95); }
    to { opacity: 1; transform: scale(1); }
}
.badge-allow {
    background: hsla(160, 40%, 12%, 0.6);
    color: #5cb88a; border: 1px solid rgba(92,184,138,0.2);
    box-shadow: 0 4px 20px rgba(92,184,138,0.08);
}
.badge-review {
    background: hsla(40, 35%, 12%, 0.6);
    color: #c8a34e; border: 1px solid rgba(200,163,78,0.2);
    box-shadow: 0 4px 20px rgba(200,163,78,0.08);
}
.badge-block {
    background: hsla(0, 35%, 14%, 0.6);
    color: #c86060; border: 1px solid rgba(200,96,96,0.2);
    box-shadow: 0 4px 20px rgba(200,96,96,0.08);
}

/* ── Score ring ── */
.score-ring {
    background: hsl(220, 14%, 13%); border-radius: 16px; padding: 1.5rem;
    text-align: center; border: 1px solid rgba(100,120,150,0.1);
    box-shadow: 0 2px 12px rgba(0,0,0,0.15);
}
.score-ring .big-num {
    font-size: 3.2rem; font-weight: 900; margin: 0; line-height: 1;
}
.score-ring .score-label {
    font-size: 0.7rem; color: #5a6370; text-transform: uppercase;
    letter-spacing: 2px; margin: 0.4rem 0 0 0; font-weight: 600;
}

/* ── Risk pills ── */
.risk-pill {
    display: inline-block; border-radius: 99px;
    padding: 0.3rem 0.9rem; font-size: 0.75rem; font-weight: 600;
    margin: 0.15rem; animation: pill-in 0.3s ease-out both;
}
@keyframes pill-in {
    from { opacity: 0; transform: translateX(-8px); }
    to { opacity: 1; transform: translateX(0); }
}
.pill-warn {
    background: hsla(40, 30%, 14%, 0.6); color: #c8a34e;
    border: 1px solid rgba(200,163,78,0.2);
}
.pill-danger {
    background: hsla(0, 30%, 14%, 0.6); color: #c86060;
    border: 1px solid rgba(200,96,96,0.2);
}
.pill-info {
    background: hsla(215, 25%, 14%, 0.6); color: #7da0cc;
    border: 1px solid rgba(125,160,204,0.2);
}

/* ── API console ── */
.api-console {
    background: hsl(220, 18%, 8%); border-radius: 12px; padding: 1rem 1.2rem;
    font-family: 'Courier New', monospace; font-size: 0.78rem;
    color: #9aa3b0; border: 1px solid rgba(100,120,150,0.1);
    overflow-x: auto; white-space: pre-wrap; word-break: break-word;
    box-shadow: 0 4px 16px rgba(0,0,0,0.2);
}
.method-tag {
    display: inline-block; background: hsl(215, 30%, 28%); color: #b0c4de;
    font-weight: 700; font-size: 0.68rem; padding: 0.12rem 0.5rem;
    border-radius: 4px; margin-right: 0.4rem;
}
.url-text { color: #7da0cc; font-weight: 600; }

/* ── Monitoring row ── */
.mon-row {
    display: flex; align-items: center; gap: 0.8rem;
    padding: 0.7rem 1rem; border-radius: 10px; margin: 0.3rem 0;
    background: hsl(220, 14%, 13%); border: 1px solid rgba(100,120,150,0.08);
    transition: background 0.15s, transform 0.15s;
    font-size: 0.82rem;
}
.mon-row:hover { background: hsl(220, 14%, 15%); transform: translateX(3px); }
.mon-dot {
    width: 10px; height: 10px; border-radius: 50%; flex-shrink: 0;
    animation: dot-pulse 2s ease-in-out infinite;
}
@keyframes dot-pulse {
    0%, 100% { opacity: 1; } 50% { opacity: 0.4; }
}
.dot-green { background: #5cb88a; }
.dot-amber { background: #c8a34e; }
.dot-red { background: #c86060; }

/* ── Section title ── */
.sec-title {
    font-size: 0.7rem; text-transform: uppercase; letter-spacing: 3px;
    color: #4a5260; margin: 1.5rem 0 0.6rem 0; font-weight: 700;
}

/* ── Factor bar ── */
.factor-bar-wrap {
    background: hsl(220, 14%, 13%); border-radius: 12px; padding: 1rem 1.2rem;
    margin: 0.4rem 0; border: 1px solid rgba(100,120,150,0.08);
    transition: transform 0.15s;
}
.factor-bar-wrap:hover { transform: translateX(3px); }
.factor-name { font-weight: 700; color: #b0bac8; font-size: 0.85rem; }
.factor-reason { color: #5a6370; font-size: 0.75rem; margin-top: 0.1rem; }
.factor-track {
    height: 6px; background: hsl(220, 10%, 18%); border-radius: 3px;
    margin-top: 0.5rem; overflow: hidden;
}
.factor-fill {
    height: 100%; border-radius: 3px;
    transition: width 0.8s cubic-bezier(0.4, 0, 0.2, 1);
}

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, hsl(215, 30%, 24%) 0%, hsl(215, 28%, 32%) 100%) !important;
    color: #b0c4de !important; border: 1px solid rgba(100,130,180,0.15) !important;
    border-radius: 12px !important; font-weight: 600 !important;
    padding: 0.7rem 1.5rem !important; font-size: 0.9rem !important;
    box-shadow: 0 4px 14px rgba(0,0,0,0.2) !important;
    transition: all 0.2s !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(0,0,0,0.3) !important;
    background: linear-gradient(135deg, hsl(215, 30%, 28%) 0%, hsl(215, 28%, 36%) 100%) !important;
}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    background: hsl(220, 14%, 13%); border-radius: 10px; padding: 0.2rem;
    border: 1px solid rgba(100,120,150,0.1);
}
.stTabs [data-baseweb="tab"] {
    border-radius: 8px !important; font-weight: 600 !important;
    color: #6a7380 !important;
}
.stTabs [aria-selected="true"] {
    color: #b0bac8 !important;
}

/* ── Streamlit overrides for dark ── */
.stTextInput > div > div > input,
.stNumberInput > div > div > input,
.stSelectbox > div > div,
.stTextArea > div > div > textarea {
    background: hsl(220, 14%, 11%) !important;
    color: #b0bac8 !important;
    border-color: rgba(100,120,150,0.12) !important;
}
.stSlider [data-baseweb="slider"] { }
label { color: #7a8290 !important; }
.stMarkdown p, .stMarkdown li { color: #9aa3b0; }
</style>
"""
