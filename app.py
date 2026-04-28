"""
Real-Time Fraud Guard System (Razorpay-style)
Blue/white payment-app UI · Multi-page · Interactive
"""
import json, uuid, datetime, random
import streamlit as st
from styles import CSS

# ═══════════════════════════════════════════════
# 1. FRAUD ENGINE
# ═══════════════════════════════════════════════
WEIGHTS = {"amount": 0.30, "user_type": 0.15, "location": 0.20, "velocity": 0.20, "time": 0.15}
THRESHOLDS = {"allow": 0.4, "review": 0.7}

def _score_amount(a):
    if a <= 1000: return 0.0, "Low-value transaction"
    if a <= 10000: return 0.3, "Moderate transaction value"
    if a <= 50000: return 0.6, "High-value transaction"
    if a <= 200000: return 0.85, "Very high-value transaction"
    return 1.0, "Extremely high-value (>₹2L)"

def _score_user(u):
    return (0.1, "Existing user — established trust") if u == "existing" else (0.8, "New user — no history")

def _score_loc(l):
    m = {"same_city": (0.0, "Same city"), "different_city": (0.5, "Different city"), "international": (0.9, "International — elevated risk")}
    return m.get(l, (0.5, "Unknown"))

def _score_vel(v):
    if v <= 1: return 0.0, "Normal frequency"
    if v <= 3: return 0.3, "Slightly elevated"
    if v <= 6: return 0.65, "High frequency — possible card testing"
    return 1.0, "Extreme burst — likely automated"

def _score_time(t):
    return (0.1, "Daytime (06:00–22:00)") if t == "day" else (0.7, "Nighttime (22:00–06:00)")

SCORERS = {"amount": lambda t: _score_amount(t["amount"]),
           "user_type": lambda t: _score_user(t["user_type"]),
           "location": lambda t: _score_loc(t["location"]),
           "velocity": lambda t: _score_vel(t["txn_last_hour"]),
           "time": lambda t: _score_time(t["time_of_day"])}

def compute_fraud_score(txn):
    factors = {k: fn(txn) for k, fn in SCORERS.items()}
    score = round(min(max(sum(WEIGHTS[k]*factors[k][0] for k in WEIGHTS), 0), 1), 4)
    decision = "ALLOW" if score <= THRESHOLDS["allow"] else ("REVIEW" if score <= THRESHOLDS["review"] else "BLOCK")
    breakdown = [{"factor": k, "raw": factors[k][0], "weight": WEIGHTS[k],
                  "contribution": round(WEIGHTS[k]*factors[k][0], 4), "reason": factors[k][1]} for k in WEIGHTS]
    return {"fraud_score": score, "decision": decision,
            "flags": [b["reason"] for b in breakdown if b["contribution"] > 0.05], "breakdown": breakdown}

# ═══════════════════════════════════════════════
# 2. API SIMULATION
# ═══════════════════════════════════════════════
def check_fraud(txn):
    r = compute_fraud_score(txn)
    actions = {"ALLOW": "PROCEED_TO_PAYMENT", "REVIEW": "HOLD_FOR_MANUAL_REVIEW", "BLOCK": "DECLINE_TRANSACTION"}
    return {"status": "success", "transaction_id": str(uuid.uuid4())[:12].upper(),
            "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "fraud_score": r["fraud_score"], "decision": r["decision"], "flags": r["flags"],
            "score_breakdown": r["breakdown"], "gateway_action": actions[r["decision"]]}

# ═══════════════════════════════════════════════
# 3. SAMPLE DATA GENERATOR
# ═══════════════════════════════════════════════
def generate_sample():
    return {"amount": random.choice([500, 2500, 8000, 25000, 75000, 150000, 500000]),
            "user_type": random.choice(["new", "existing"]),
            "location": random.choice(["same_city", "different_city", "international"]),
            "txn_last_hour": random.randint(0, 12),
            "time_of_day": random.choice(["day", "night"])}

# ═══════════════════════════════════════════════
# 4. UI PAGES
# ═══════════════════════════════════════════════
def page_dashboard():
    st.markdown("""<div class="fg-header">
        <h1>Fraud Guard</h1>
        <p>Real-Time Rule-Based Fraud Detection · Payment Gateway Integration</p>
    </div>""", unsafe_allow_html=True)

    h = st.session_state.history
    total = len(h)
    allowed = sum(1 for e in h if e["response"]["decision"] == "ALLOW")
    reviewed = sum(1 for e in h if e["response"]["decision"] == "REVIEW")
    blocked = sum(1 for e in h if e["response"]["decision"] == "BLOCK")
    avg = sum(e["response"]["fraud_score"] for e in h) / total if total else 0

    c1, c2, c3, c4, c5 = st.columns(5)
    stats = [(c1, str(total), "Total Scanned"), (c2, str(allowed), "Allowed"),
             (c3, str(reviewed), "Under Review"), (c4, str(blocked), "Blocked"),
             (c5, f"{avg:.2f}", "Avg Score")]
    for col, val, lbl in stats:
        with col:
            st.markdown(f'<div class="stat-card"><p class="stat-value">{val}</p><p class="stat-label">{lbl}</p></div>', unsafe_allow_html=True)

    st.markdown("")
    col_l, col_r = st.columns([3, 2])

    with col_l:
        st.markdown('<p class="sec-title">Quick Scan</p>', unsafe_allow_html=True)
        with st.container():
            c1, c2 = st.columns(2)
            with c1:
                amount = st.number_input("Amount (INR)", 1, 10_000_000, 25000, 500)
                user_type = st.selectbox("User Type", ["new", "existing"],
                    format_func=lambda x: "New User" if x == "new" else "Existing User")
                time_of_day = st.selectbox("Time of Day", ["day", "night"],
                    format_func=lambda x: "Daytime (06–22h)" if x == "day" else "Nighttime (22–06h)")
            with c2:
                location = st.selectbox("Location", ["same_city", "different_city", "international"],
                    format_func={"same_city": "Same City", "different_city": "Different City", "international": "International"}.get)
                txn_last_hour = st.slider("Txns in Last Hour", 0, 15, 1)

            if st.button("Analyse Transaction", use_container_width=True, type="primary"):
                txn = {"amount": amount, "user_type": user_type, "location": location,
                       "txn_last_hour": txn_last_hour, "time_of_day": time_of_day}
                resp = check_fraud(txn)
                st.session_state.history.append({"txn": txn, "response": resp})
                st.session_state.last_result = resp
                st.rerun()

        if "last_result" in st.session_state:
            _render_mini_result(st.session_state.last_result)

    with col_r:
        st.markdown('<p class="sec-title">Live Feed</p>', unsafe_allow_html=True)
        if not h:
            st.info("Run your first scan to see activity here.")
        for entry in list(reversed(h))[:8]:
            r = entry["response"]
            d, s = r["decision"], r["fraud_score"]
            dot = "dot-green" if d == "ALLOW" else ("dot-amber" if d == "REVIEW" else "dot-red")
            col_d = "#059669" if d == "ALLOW" else ("#d97706" if d == "REVIEW" else "#dc2626")
            st.markdown(f"""<div class="mon-row">
                <span class="mon-dot {dot}"></span>
                <span style="flex:1;color:#334155"><b>{r['transaction_id']}</b></span>
                <span style="color:#64748b">₹{entry['txn']['amount']:,.0f}</span>
                <span style="color:{col_d};font-weight:700">{d}</span>
                <span style="color:#94a3b8;font-size:0.75rem">{s:.2f}</span>
            </div>""", unsafe_allow_html=True)


def _render_mini_result(r):
    score, decision = r["fraud_score"], r["decision"]
    css = "badge-allow" if decision == "ALLOW" else ("badge-review" if decision == "REVIEW" else "badge-block")
    label = {"ALLOW": "ALLOW", "REVIEW": "REVIEW", "BLOCK": "BLOCK"}[decision]
    sc_color = {"ALLOW": "#059669", "REVIEW": "#d97706", "BLOCK": "#dc2626"}[decision]

    st.markdown("")
    a, b = st.columns(2)
    with a:
        st.markdown(f'<div class="decision-badge {css}">{label}</div>', unsafe_allow_html=True)
    with b:
        st.markdown(f"""<div class="score-ring">
            <p class="score-label">Fraud Score</p>
            <p class="big-num" style="color:{sc_color}">{score:.2f}</p>
        </div>""", unsafe_allow_html=True)
    st.progress(min(score, 1.0))

    if r["flags"]:
        pills = "".join(f'<span class="risk-pill pill-warn">{f}</span>' for f in r["flags"])
        st.markdown(pills, unsafe_allow_html=True)


def page_analyse():
    st.markdown("""<div class="fg-header">
        <h1>Deep Analysis</h1>
        <p>Full transaction scoring with factor-level explainability</p>
    </div>""", unsafe_allow_html=True)

    with st.container():
        st.markdown('<p class="sec-title">Transaction Parameters</p>', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)
        with c1:
            amount = st.number_input("Amount (INR)", 1, 10_000_000, 25000, 500, key="da")
            user_type = st.selectbox("User Type", ["new", "existing"], key="du",
                format_func=lambda x: "New User" if x == "new" else "Existing User")
        with c2:
            location = st.selectbox("Location", ["same_city", "different_city", "international"], key="dl",
                format_func={"same_city": "Same City", "different_city": "Different City", "international": "International"}.get)
            txn_last_hour = st.slider("Txns Last Hour", 0, 15, 1, key="dv")
        with c3:
            time_of_day = st.selectbox("Time of Day", ["day", "night"], key="dt",
                format_func=lambda x: "Daytime" if x == "day" else "Nighttime")
            st.markdown("")
            run = st.button("Run Deep Analysis", use_container_width=True, type="primary")

    if run:
        txn = {"amount": amount, "user_type": user_type, "location": location,
               "txn_last_hour": txn_last_hour, "time_of_day": time_of_day}
        resp = check_fraud(txn)
        st.session_state.history.append({"txn": txn, "response": resp})

        score, decision = resp["fraud_score"], resp["decision"]
        css = "badge-allow" if decision == "ALLOW" else ("badge-review" if decision == "REVIEW" else "badge-block")
        dlabel = {"ALLOW": "ALLOW", "REVIEW": "REVIEW", "BLOCK": "BLOCK"}[decision]
        sc_color = {"ALLOW": "#059669", "REVIEW": "#d97706", "BLOCK": "#dc2626"}[decision]

        st.markdown("")
        a, b = st.columns(2)
        with a:
            st.markdown(f'<div class="decision-badge {css}">{dlabel}</div>', unsafe_allow_html=True)
        with b:
            st.markdown(f"""<div class="score-ring">
                <p class="score-label">Fraud Score</p>
                <p class="big-num" style="color:{sc_color}">{score:.2f}</p>
            </div>""", unsafe_allow_html=True)

        st.progress(min(score, 1.0))
        st.info(f"**Gateway Action:** `{resp['gateway_action']}`  ·  **TXN:** `{resp['transaction_id']}`")

        if resp["flags"]:
            st.markdown('<p class="sec-title">Risk Flags</p>', unsafe_allow_html=True)
            pills = "".join(f'<span class="risk-pill pill-warn">{f}</span>' for f in resp["flags"])
            st.markdown(pills, unsafe_allow_html=True)

        # Factor breakdown
        st.markdown('<p class="sec-title">Factor Breakdown</p>', unsafe_allow_html=True)
        bar_colors = {"amount": "#3b82f6", "user_type": "#8b5cf6", "location": "#06b6d4",
                      "velocity": "#f59e0b", "time": "#ec4899"}
        for b in resp["score_breakdown"]:
            pct = int(b["raw"] * 100)
            color = bar_colors.get(b["factor"], "#3b82f6")
            st.markdown(f"""<div class="factor-bar-wrap">
                <div class="factor-name">{b['factor'].replace('_',' ').title()}
                    <span style="float:right;color:{color};font-size:0.8rem">{b['contribution']:.4f}</span></div>
                <div class="factor-reason">{b['reason']} · raw={b['raw']:.2f} × w={b['weight']:.2f}</div>
                <div class="factor-track"><div class="factor-fill" style="width:{pct}%;background:{color}"></div></div>
            </div>""", unsafe_allow_html=True)


def page_api():
    st.markdown("""<div class="fg-header">
        <h1>API Explorer</h1>
        <p>Simulate payment gateway integration · Request / Response inspector</p>
    </div>""", unsafe_allow_html=True)

    st.markdown('<p class="sec-title">How It Works</p>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    steps = [("01", "Gateway sends transaction", "Payment processor calls check_fraud() before authorising."),
             ("02", "Engine scores the risk", "5 weighted factors produce a normalised score 0–1."),
             ("03", "Decision returned", "ALLOW / REVIEW / BLOCK with full explainability.")]
    for col, (icon, title, desc) in zip([c1, c2, c3], steps):
        with col:
            st.markdown(f"""<div class="glass-card" style="text-align:center">
                <div style="font-size:2rem">{icon}</div>
                <div style="font-weight:700;color:#1e293b;margin:0.3rem 0">{title}</div>
                <div style="color:#64748b;font-size:0.82rem">{desc}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("")
    tab1, tab2 = st.tabs(["Try It Live", "Integration Code"])

    with tab1:
        st.markdown('<span class="method-tag">POST</span><span class="url-text">https://api.fraudguard.io/v1/fraud/check</span>', unsafe_allow_html=True)
        payload_str = st.text_area("Request Body (JSON)", value=json.dumps(generate_sample(), indent=2), height=180)
        if st.button("Send Request", use_container_width=True, type="primary"):
            try:
                txn = json.loads(payload_str)
                resp = check_fraud(txn)
                st.session_state.history.append({"txn": txn, "response": resp})
                st.markdown('<p class="sec-title">Response · 200 OK</p>', unsafe_allow_html=True)
                st.markdown(f'<div class="api-console">{json.dumps(resp, indent=2)}</div>', unsafe_allow_html=True)
            except Exception as e:
                st.error(f"Invalid JSON: {e}")

    with tab2:
        st.code("""import requests

payload = {
    "amount": 75000,
    "user_type": "new",
    "location": "international",
    "txn_last_hour": 5,
    "time_of_day": "night"
}

resp = requests.post(
    "https://api.fraudguard.io/v1/fraud/check",
    json=payload
)
data = resp.json()

if data["decision"] == "ALLOW":
    proceed_with_payment()
elif data["decision"] == "REVIEW":
    queue_for_manual_review()
else:
    decline_transaction()

# Access explainability
for factor in data["score_breakdown"]:
    print(f"{factor['factor']}: {factor['reason']}")
""", language="python")


def page_monitor():
    st.markdown("""<div class="fg-header">
        <h1>Monitoring Center</h1>
        <p>Transaction audit log · Risk analytics · Batch simulation</p>
    </div>""", unsafe_allow_html=True)

    h = st.session_state.history

    # Batch sim
    st.markdown('<p class="sec-title">Batch Simulation</p>', unsafe_allow_html=True)
    n = st.slider("Generate random transactions", 5, 50, 10)
    if st.button("Run Batch Simulation", use_container_width=True, type="primary"):
        for _ in range(n):
            txn = generate_sample()
            resp = check_fraud(txn)
            st.session_state.history.append({"txn": txn, "response": resp})
        st.rerun()

    h = st.session_state.history  # refresh
    if not h:
        st.info("No transactions yet. Use the form above to generate batch data.")
        return

    # Stats
    total = len(h)
    allowed = sum(1 for e in h if e["response"]["decision"] == "ALLOW")
    reviewed = sum(1 for e in h if e["response"]["decision"] == "REVIEW")
    blocked = sum(1 for e in h if e["response"]["decision"] == "BLOCK")

    c1, c2, c3, c4 = st.columns(4)
    for col, val, lbl, clr in [(c1, total, "Total", "#3b82f6"), (c2, allowed, "Allowed", "#10b981"),
                                (c3, reviewed, "Review", "#f59e0b"), (c4, blocked, "Blocked", "#ef4444")]:
        with col:
            st.markdown(f"""<div class="stat-card">
                <p class="stat-value" style="background:none;-webkit-text-fill-color:{clr}">{val}</p>
                <p class="stat-label">{lbl}</p></div>""", unsafe_allow_html=True)

    # Full log
    st.markdown('<p class="sec-title">Transaction Log</p>', unsafe_allow_html=True)
    for entry in list(reversed(h))[:30]:
        r = entry["response"]
        d, s = r["decision"], r["fraud_score"]
        dot = "dot-green" if d == "ALLOW" else ("dot-amber" if d == "REVIEW" else "dot-red")
        col_d = "#059669" if d == "ALLOW" else ("#d97706" if d == "REVIEW" else "#dc2626")
        loc_lbl = entry["txn"]["location"].replace("_", " ").title()
        st.markdown(f"""<div class="mon-row">
            <span class="mon-dot {dot}"></span>
            <span style="color:#334155;font-weight:600;min-width:110px">{r['transaction_id']}</span>
            <span style="color:#64748b;min-width:90px">₹{entry['txn']['amount']:,.0f}</span>
            <span style="color:#94a3b8;min-width:100px;font-size:0.78rem">{loc_lbl}</span>
            <span style="color:{col_d};font-weight:700;min-width:70px">{d}</span>
            <span style="color:#94a3b8;font-size:0.78rem">{s:.2f}</span>
            <span style="color:#cbd5e1;font-size:0.7rem;margin-left:auto">{r['timestamp'][:19]}</span>
        </div>""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════
# 5. MAIN
# ═══════════════════════════════════════════════
def main():
    st.set_page_config(page_title="Fraud Guard · Real-Time Detection", page_icon="FG", layout="wide")
    st.markdown(CSS, unsafe_allow_html=True)

    if "history" not in st.session_state:
        st.session_state.history = []

    with st.sidebar:
        st.markdown("## Fraud Guard")
        st.caption("v2.0 · Payment Security")
        st.markdown("---")
        page = st.radio("Navigation", ["Dashboard", "Deep Analysis", "API Explorer", "Monitoring"],
                        label_visibility="collapsed")
        st.markdown("---")
        st.caption(f"{len(st.session_state.history)} transactions scanned")
        if st.button("Clear History", use_container_width=True):
            st.session_state.history = []
            if "last_result" in st.session_state:
                del st.session_state.last_result
            st.rerun()

    pages = {"Dashboard": page_dashboard, "Deep Analysis": page_analyse,
             "API Explorer": page_api, "Monitoring": page_monitor}
    pages[page]()

if __name__ == "__main__":
    main()
