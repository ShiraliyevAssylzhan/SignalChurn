import math
import joblib
import numpy as np
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Signal", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"], button, input, select {
    font-family: 'Manrope', sans-serif !important;
    color: #F5F5F7;
}
[data-testid="stAppViewContainer"] {
    background-color: #0C0C0E;
}
[data-testid="stHeader"],
[data-testid="stToolbar"],
#MainMenu,
footer {
    display: none !important;
}
.block-container {
    max-width: 740px;
    padding-top: 1.4rem !important;
    padding-bottom: 2rem !important;
}
h1 a, h2 a, h3 a, [data-testid="stHeaderActionElements"] {
    display: none !important;
}
@keyframes fadeTransition {
    from {
        opacity: 0;
        transform: translateY(8px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}
.fade-screen {
    animation: fadeTransition 0.28s ease-out both;
}
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #151518 !important;
    border: 1px solid #232328 !important;
    border-radius: 18px !important;
    padding: 16px 20px !important;
}
[data-testid="stExpander"] {
    background-color: #1C1C20 !important;
    border: none !important;
    border-radius: 12px !important;
}
[data-testid="stExpander"] details,
[data-testid="stExpander"] summary {
    border: none !important;
}
[data-baseweb="select"] > div {
    background-color: #242429 !important;
    border: none !important;
    border-radius: 10px !important;
}
[data-testid="stNumberInput"] input {
    font-variant-numeric: tabular-nums;
}
[data-testid="stNumberInput"] [data-testid="stInputInstructions"],
[data-testid="stNumberInput"] small,
[data-testid="InputInstructions"],
div[class*="InputInstructions"] {
    display: none !important;
    visibility: hidden !important;
    opacity: 0 !important;
    height: 0 !important;
    max-height: 0 !important;
    overflow: hidden !important;
    pointer-events: none !important;
}
div[data-testid="stButton"] button[kind="primary"] {
    background-color: #F5F5F7;
    color: #0C0C0E;
    border: none;
    border-radius: 12px;
    font-weight: 700;
    font-size: 15px;
    padding: 0.7rem 1.2rem;
    transition: background-color 0.18s ease, color 0.18s ease;
}
div[data-testid="stButton"] button[kind="primary"]:hover {
    background-color: #E85D2A;
    color: #F5F5F7;
}
div[data-testid="stButton"] button[kind="secondary"] {
    background-color: #151518;
    color: #A1A1A8;
    border: 1px solid #26262C;
    border-radius: 10px;
    font-weight: 600;
    font-size: 13.5px;
    padding: 0.45rem 0.9rem;
    transition: border-color 0.16s ease, color 0.16s ease, background-color 0.16s ease;
}
div[data-testid="stButton"] button[kind="secondary"]:hover {
    border-color: #52525B;
    color: #F5F5F7;
}
div[data-testid="stButton"] button[kind="secondary"]:disabled {
    background-color: #221916 !important;
    border: 1px solid #E85D2A !important;
    color: #F5F5F7 !important;
    opacity: 1 !important;
    cursor: default !important;
}
.topbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1.2rem;
}
.brand-wrap {
    display: flex;
    align-items: center;
    gap: 10px;
}
.brand-text {
    font-size: 22px;
    font-weight: 800;
    letter-spacing: -0.7px;
    color: #F5F5F7;
}
.top-note {
    font-size: 13px;
    font-weight: 500;
    color: #8E8E93;
}
.intro-title {
    font-size: 32px;
    font-weight: 700;
    letter-spacing: -1px;
    line-height: 1.15;
    color: #F5F5F7;
    margin: 0 0 6px 0;
}
.intro-sub {
    font-size: 14.5px;
    color: #8E8E93;
    margin: 0 0 14px 0;
}
.section-label {
    font-size: 12.5px;
    font-weight: 600;
    color: #8E8E93;
    margin-bottom: 8px;
}
.hero-result {
    background: #151518;
    border: 1px solid #232328;
    border-radius: 20px;
    padding: 20px 24px;
    margin-bottom: 14px;
}
.hero-top {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    gap: 20px;
    margin-bottom: 14px;
}
.hero-kicker {
    font-size: 13.5px;
    font-weight: 600;
    margin-bottom: 4px;
}
.hero-verdict {
    font-size: 38px;
    font-weight: 800;
    letter-spacing: -1.3px;
    line-height: 1.05;
    color: #F5F5F7;
    margin: 0;
}
.hero-desc {
    font-size: 14px;
    color: #9A9AA0;
    margin-top: 6px;
}
.hero-pct {
    font-size: 58px;
    font-weight: 800;
    letter-spacing: -2.8px;
    line-height: 0.9;
    font-variant-numeric: tabular-nums;
}
.wave-wrap {
    margin: 8px 0 14px 0;
}
.metrics-row {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 14px;
    padding-top: 16px;
    border-top: 1px solid #232328;
}
.metric-name {
    font-size: 12px;
    color: #8E8E93;
    margin-bottom: 3px;
}
.metric-val {
    font-size: 16px;
    font-weight: 700;
    color: #F5F5F7;
    font-variant-numeric: tabular-nums;
}
.cards-two {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 14px;
    align-items: stretch;
}
.surface-card {
    background: #151518;
    border: 1px solid #232328;
    border-radius: 18px;
    padding: 18px 20px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}
.card-title {
    font-size: 13px;
    font-weight: 600;
    color: #8E8E93;
    margin-bottom: 12px;
}
.bars-grid {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 10px;
}
.bar-item {
    display: flex;
    flex-direction: column;
}
.bar-track {
    height: 84px;
    background: #0C0C0E;
    border-radius: 8px;
    display: flex;
    align-items: flex-end;
    overflow: hidden;
    margin-bottom: 6px;
}
.bar-fill {
    width: 100%;
    border-radius: 6px;
}
.bar-label {
    font-size: 12px;
    font-weight: 700;
}
.bar-pct {
    font-size: 11px;
    color: #8E8E93;
    font-variant-numeric: tabular-nums;
    margin-top: 2px;
}
.advice-title {
    font-size: 18px;
    font-weight: 700;
    letter-spacing: -0.3px;
    color: #F5F5F7;
    margin: 0 0 6px 0;
}
.advice-copy {
    font-size: 13.5px;
    color: #A1A1A8;
    line-height: 1.55;
    margin: 0;
}
.tags-row {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 14px;
}
.tag-item {
    background: #222227;
    color: #E4E4E7;
    font-size: 12px;
    font-weight: 500;
    padding: 5px 10px;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

model = joblib.load("model.joblib")
scaler = joblib.load("scaler.joblib")

AGE_OPTIONS = {
    "15 years": 1,
    "25 years": 2,
    "30 years": 3,
    "45 years": 4,
    "55 years": 5,
}

# exact numerical columns scaled during training (three contain double spaces in raw CSV)
NUM_COLS = [
    "Call  Failure",
    "Subscription  Length",
    "Charge  Amount",
    "Seconds of Use",
    "Frequency of use",
    "Distinct Called Numbers",
    "Age Group",
    "Customer Value",
    "Seconds per Call",
    "Frequency of SMS (log)",
]

PRESETS = {
    "Customer 4821": {
        "complains": False,
        "status": False,
        "tariff": "Pay-as-you-go",
        "age_group": "30 years",
        "sub_len": 38,
        "charge": 0,
        "seconds": 4370,
        "calls": 71,
        "sms": 5,
        "distinct_num": 17,
        "failures": 8,
        "value": 200.0,
    },
    "Customer 1094": {
        "complains": True,
        "status": True,
        "tariff": "Pay-as-you-go",
        "age_group": "30 years",
        "sub_len": 35,
        "charge": 0,
        "seconds": 800,
        "calls": 15,
        "sms": 21,
        "distinct_num": 21,
        "failures": 6,
        "value": 40.0,
    },
}

LOGO_SVG = (
    '<svg width="22" height="20" viewBox="0 0 22 20" fill="none" xmlns="http://www.w3.org/2000/svg">'
    '<rect x="1" y="10" width="4" height="9" rx="1.5" fill="#F5F5F7"/>'
    '<rect x="9" y="5" width="4" height="14" rx="1.5" fill="#F5F5F7"/>'
    '<rect x="17" y="1" width="4" height="18" rx="1.5" fill="#E85D2A"/>'
    '</svg>'
)


def scroll_top(nonce):
    components.html(
        f"""
        <script>
        const topWin = window.parent || window;
        topWin.scrollTo({{ top: 0, behavior: 'smooth' }});
        const doc = topWin.document;
        const hideHints = () => {{
            doc.querySelectorAll('[data-testid="stInputInstructions"], [data-testid="InputInstructions"]').forEach(el => {{
                el.style.display = 'none';
                el.style.visibility = 'hidden';
                el.style.height = '0px';
            }});
        }};
        hideHints();
        new MutationObserver(hideHints).observe(doc.body, {{ childList: true, subtree: true }});
        </script>
        <!-- nonce: {nonce} -->
        """,
        height=0,
    )


def plural(n, singular_word, plural_word):
    return f"{n} {singular_word if n == 1 else plural_word}"


def is_same_profile(a, b):
    return (
        bool(a["complains"]) == bool(b["complains"])
        and bool(a["status"]) == bool(b["status"])
        and a["tariff"] == b["tariff"]
        and a["age_group"] == b["age_group"]
        and int(a["sub_len"]) == int(b["sub_len"])
        and int(a["charge"]) == int(b["charge"])
        and int(a["seconds"]) == int(b["seconds"])
        and int(a["calls"]) == int(b["calls"])
        and int(a["sms"]) == int(b["sms"])
        and int(a["distinct_num"]) == int(b["distinct_num"])
        and int(a["failures"]) == int(b["failures"])
        and abs(float(a["value"]) - float(b["value"])) < 1e-6
    )


def score_customer(vals):
    complains = 1 if vals["complains"] else 0
    status = 1 if vals["status"] else 0
    tariff = 1 if vals["tariff"] == "Contractual" else 0
    age_group = AGE_OPTIONS[vals["age_group"]]

    avg_call = (vals["seconds"] / vals["calls"]) if vals["calls"] > 0 else 0.0
    sms_log = float(np.log(vals["sms"] + 1))

    row = pd.DataFrame([{
        "Call  Failure": vals["failures"],
        "Complains": complains,
        "Subscription  Length": vals["sub_len"],
        "Charge  Amount": vals["charge"],
        "Seconds of Use": vals["seconds"],
        "Frequency of use": vals["calls"],
        "Distinct Called Numbers": vals["distinct_num"],
        "Age Group": age_group,
        "Tariff Plan": tariff,
        "Status": status,
        "Customer Value": float(vals["value"]),
        "Seconds per Call": avg_call,
        "Frequency of SMS (log)": sms_log,
    }])

    row[NUM_COLS] = scaler.transform(row[NUM_COLS])

    pred = int(model.predict(row)[0])
    churn_prob = float(model.predict_proba(row)[0][1])
    churn_votes = int(round(churn_prob * 5))
    stay_votes = 5 - churn_votes

    neighbors = []
    try:
        dists, idxs = model.kneighbors(row, n_neighbors=5)
        for d, idx in zip(dists[0], idxs[0]):
            label = int(model.classes_[model._y[idx]])
            sim = int(round(100.0 / (1.0 + 0.35 * float(d))))
            neighbors.append({"left": label == 1, "sim": max(20, min(99, sim))})
    except Exception:
        for i in range(5):
            neighbors.append({"left": i < churn_votes, "sim": 82 - i * 5})

    val_float = round(float(vals["value"]), 2)
    value_txt = f"{int(val_float)}" if val_float.is_integer() else f"{val_float:.2f}"

    return {
        "pred": pred,
        "churn_prob": churn_prob,
        "churn_votes": churn_votes,
        "stay_votes": stay_votes,
        "neighbors": neighbors,
        "avg_call": int(round(avg_call)),
        "minutes": int(round(vals["seconds"] / 60.0)),
        "sub_len": int(vals["sub_len"]),
        "complains": vals["complains"],
        "status": vals["status"],
        "seconds": int(vals["seconds"]),
        "failures": int(vals["failures"]),
        "value_txt": value_txt,
    }


def build_wave(churn_prob, is_churn):
    width = 680
    height = 60
    mid = height / 2.0
    xs = np.linspace(0, width, 180)
    rng = np.random.default_rng(7)

    pts = []
    for i, x in enumerate(xs):
        t = (x / width) * 5.0 * math.pi
        smooth = math.sin(t) * 14.0
        noise = rng.normal(0, 1.0) * (churn_prob * 18.0)
        jagged = (math.sin(t * 9.0) * 9.0 * churn_prob) if (i % 3 == 0) else 0.0
        y = max(5.0, min(height - 5.0, mid + smooth + noise + jagged))
        pts.append(f"{x:.1f},{y:.1f}")

    stroke = "#E85D2A" if is_churn else "#D4D4D8"
    return (
        f'<svg viewBox="0 0 {width} {height}" width="100%" height="60" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">'
        f'<polyline fill="none" stroke="{stroke}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" points="{" ".join(pts)}"/>'
        f'</svg>'
    )


if "page" not in st.session_state:
    st.session_state.page = "input"
if "form_data" not in st.session_state:
    st.session_state.form_data = PRESETS["Customer 4821"].copy()
if "profile_label" not in st.session_state:
    st.session_state.profile_label = "Customer 4821"
if "form_ver" not in st.session_state:
    st.session_state.form_ver = 0
if "manual_all" not in st.session_state:
    st.session_state.manual_all = False
if "nav_nonce" not in st.session_state:
    st.session_state.nav_nonce = 0

scroll_top(st.session_state.nav_nonce)

st.markdown(f"""
<div class="topbar">
<div class="brand-wrap">{LOGO_SVG}<span class="brand-text">Signal</span></div>
<div class="top-note">Retention check</div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# SCREEN 1: INPUT PAGE
# ---------------------------------------------------------
if st.session_state.page == "input":
    fd = st.session_state.form_data
    v = st.session_state.form_ver

    st.markdown("""
<div class="fade-screen">
<div class="intro-title">Check customer retention</div>
<p class="intro-sub">Enter subscriber activity below or load a saved account to estimate churn risk.</p>
</div>
""", unsafe_allow_html=True)

    is_4821 = is_same_profile(fd, PRESETS["Customer 4821"])
    is_1094 = is_same_profile(fd, PRESETS["Customer 1094"])

    q1, q2, q3 = st.columns([1, 1, 1.8])
    if q1.button("Customer 4821", disabled=is_4821, use_container_width=True):
        st.session_state.form_data = PRESETS["Customer 4821"].copy()
        st.session_state.profile_label = "Customer 4821"
        st.session_state.form_ver += 1
        st.rerun()

    if q2.button("Customer 1094", disabled=is_1094, use_container_width=True):
        st.session_state.form_data = PRESETS["Customer 1094"].copy()
        st.session_state.profile_label = "Customer 1094"
        st.session_state.form_ver += 1
        st.rerun()

    with q3:
        new_manual = st.toggle(
            "Manual edit for all fields",
            value=st.session_state.manual_all,
            key=f"manual_all_{v}",
        )
        if new_manual != st.session_state.manual_all:
            st.session_state.manual_all = new_manual
            st.rerun()

    tariffs = ["Pay-as-you-go", "Contractual"]
    ages = list(AGE_OPTIONS.keys())

    with st.container(border=True):
        if st.session_state.manual_all:
            st.markdown('<div class="section-label">Exact manual values</div>', unsafe_allow_html=True)
            m1, m2 = st.columns(2, gap="large")
            with m1:
                complains_txt = st.selectbox(
                    "Filed a complaint",
                    ["No", "Yes"],
                    index=1 if fd["complains"] else 0,
                    key=f"m_comp_{v}",
                )
                fd["complains"] = complains_txt == "Yes"
                fd["seconds"] = int(st.number_input("Total call duration in seconds", 0, 50000, value=int(fd["seconds"]), step=1, key=f"m_sec_{v}"))
                fd["sms"] = int(st.number_input("SMS messages sent", 0, 1000, value=int(fd["sms"]), step=1, key=f"m_sms_{v}"))
                fd["failures"] = int(st.number_input("Failed calls", 0, 100, value=int(fd["failures"]), step=1, key=f"m_fail_{v}"))
                fd["tariff"] = st.selectbox("Tariff plan", tariffs, index=tariffs.index(fd["tariff"]), key=f"m_tariff_{v}")
                fd["charge"] = int(st.number_input("Charge amount tier", 0, 20, value=int(fd["charge"]), step=1, key=f"m_chg_{v}"))
            with m2:
                status_txt = st.selectbox(
                    "Line status",
                    ["Active", "Inactive"],
                    index=1 if fd["status"] else 0,
                    key=f"m_stat_{v}",
                )
                fd["status"] = status_txt == "Inactive"
                fd["calls"] = int(st.number_input("Number of calls", 0, 500, value=int(fd["calls"]), step=1, key=f"m_calls_{v}"))
                fd["distinct_num"] = int(st.number_input("Distinct numbers called", 0, 200, value=int(fd["distinct_num"]), step=1, key=f"m_dist_{v}"))
                fd["value"] = float(st.number_input("Customer value", 0.0, 5000.0, value=float(fd["value"]), step=0.5, key=f"m_val_{v}"))
                fd["age_group"] = st.selectbox("Age group", ages, index=ages.index(fd["age_group"]), key=f"m_age_{v}")
                fd["sub_len"] = int(st.number_input("Subscription length in months", 1, 120, value=int(fd["sub_len"]), step=1, key=f"m_sub_{v}"))
        else:
            st.markdown('<div class="section-label">Account status</div>', unsafe_allow_html=True)
            t1, t2 = st.columns(2)
            fd["complains"] = t1.toggle("Filed a complaint", value=fd["complains"], key=f"complains_{v}")
            fd["status"] = t2.toggle("Inactive line", value=fd["status"], key=f"status_{v}")

            st.markdown('<div class="section-label" style="margin-top:8px;">Usage and billing</div>', unsafe_allow_html=True)
            fd["seconds"] = st.slider("Total call duration in seconds", 0, 17000, value=int(fd["seconds"]), step=10, key=f"seconds_{v}")

            c1, c2 = st.columns(2, gap="medium")
            with c1:
                fd["calls"] = st.slider("Number of calls", 0, 260, value=int(fd["calls"]), step=1, key=f"calls_{v}")
                fd["failures"] = st.slider("Failed calls", 0, 40, value=int(fd["failures"]), step=1, key=f"failures_{v}")
            with c2:
                fd["value"] = float(st.slider("Customer value", 0, 2200, value=int(round(fd["value"])), step=10, key=f"value_{v}"))
                fd["sub_len"] = st.slider("Subscription length in months", 1, 60, value=int(fd["sub_len"]), step=1, key=f"sub_len_{v}")

            with st.expander("Additional account details"):
                e1, e2 = st.columns(2, gap="medium")
                with e1:
                    fd["tariff"] = st.selectbox("Tariff plan", tariffs, index=tariffs.index(fd["tariff"]), key=f"tariff_{v}")
                    fd["sms"] = st.slider("SMS messages sent", 0, 550, value=int(fd["sms"]), step=5, key=f"sms_{v}")
                with e2:
                    fd["age_group"] = st.selectbox("Age group", ages, index=ages.index(fd["age_group"]), key=f"age_{v}")
                    fd["distinct_num"] = st.slider("Distinct numbers called", 0, 100, value=int(fd["distinct_num"]), step=1, key=f"distinct_{v}")
                    fd["charge"] = st.slider("Charge amount tier", 0, 10, value=int(fd["charge"]), step=1, key=f"charge_{v}")

    if st.button("Check retention risk", type="primary", use_container_width=True):
        matched_name = "Custom customer"
        for preset_name, preset_vals in PRESETS.items():
            if is_same_profile(fd, preset_vals):
                matched_name = preset_name
                break
        st.session_state.profile_label = matched_name
        st.session_state.page = "result"
        st.session_state.nav_nonce += 1
        st.rerun()

# ---------------------------------------------------------
# SCREEN 2: RESULT PAGE
# ---------------------------------------------------------
else:
    res = score_customer(st.session_state.form_data)
    is_churn = res["pred"] == 1

    n1, n2, _ = st.columns([1, 1.25, 2.15])
    if n1.button("Edit details", use_container_width=True):
        st.session_state.page = "input"
        st.session_state.form_ver += 1
        st.session_state.nav_nonce += 1
        st.rerun()

    other_name = "Customer 1094" if st.session_state.profile_label == "Customer 4821" else "Customer 4821"
    if n2.button(f"Switch to {other_name}", use_container_width=True):
        st.session_state.form_data = PRESETS[other_name].copy()
        st.session_state.profile_label = other_name
        st.session_state.form_ver += 1
        st.session_state.nav_nonce += 1
        st.rerun()

    if is_churn:
        accent = "#E85D2A"
        kicker = f"{st.session_state.profile_label}, high risk"
        verdict = "Likely to leave"
        desc = f"{res['churn_votes']} of 5 most similar subscribers cancelled their line."
        advice_title = "Follow up before cancellation"
        advice_copy = "This profile closely matches customers who left. Reach out soon, solve open issues, and offer a better plan."
    else:
        accent = "#D4D4D8"
        kicker = f"{st.session_state.profile_label}, stable line"
        verdict = "Likely to stay"
        desc = f"{res['stay_votes']} of 5 most similar subscribers kept their line active."
        advice_title = "Account looks healthy"
        advice_copy = "This customer behaves like long-term active subscribers. Keep regular service with no urgent action needed."

    wave_svg = build_wave(res["churn_prob"], is_churn)

    bars_html = ""
    for nb in res["neighbors"]:
        col = "#E85D2A" if nb["left"] else "#D4D4D8"
        lbl = "Left" if nb["left"] else "Stayed"
        bars_html += (
            f'<div class="bar-item">'
            f'<div class="bar-track"><div class="bar-fill" style="height:{nb["sim"]}%;background:{col};"></div></div>'
            f'<div class="bar-label" style="color:{col};">{lbl}</div>'
            f'<div class="bar-pct">{nb["sim"]}%</div>'
            f'</div>'
        )

    factors = []
    if res["complains"]:
        factors.append("Filed a complaint")
    if res["status"]:
        factors.append("Inactive line")
    if res["seconds"] < 1200:
        factors.append("Low call duration")
    if res["failures"] >= 10:
        factors.append("Frequent failed calls")

    if factors:
        tags_html = '<div class="tags-row">' + "".join(
            f'<span class="tag-item">{f}</span>' for f in factors
        ) + "</div>"
    else:
        tags_html = '<div class="tags-row"><span class="tag-item">No risk signals detected</span></div>'

    call_time_txt = plural(res["minutes"], "minute", "minutes")
    avg_call_txt = plural(res["avg_call"], "second", "seconds")
    tenure_txt = plural(res["sub_len"], "month", "months")

    st.markdown(f"""
<div class="fade-screen">
<div class="hero-result">
<div class="hero-top">
<div>
<div class="hero-kicker" style="color:{accent};">{kicker}</div>
<div class="hero-verdict">{verdict}</div>
<div class="hero-desc">{desc}</div>
</div>
<div class="hero-pct" style="color:{accent};">{res['churn_prob'] * 100:.0f}%</div>
</div>

<div class="wave-wrap">{wave_svg}</div>

<div class="metrics-row">
<div><div class="metric-name">Call time</div><div class="metric-val">{call_time_txt}</div></div>
<div><div class="metric-name">Average call</div><div class="metric-val">{avg_call_txt}</div></div>
<div><div class="metric-name">Subscription</div><div class="metric-val">{tenure_txt}</div></div>
<div><div class="metric-name">Customer value</div><div class="metric-val">{res['value_txt']}</div></div>
</div>
</div>

<div class="cards-two">
<div class="surface-card">
<div class="card-title">5 most similar subscribers</div>
<div class="bars-grid">{bars_html}</div>
</div>
<div class="surface-card">
<div>
<div class="card-title">Recommended action</div>
<div class="advice-title">{advice_title}</div>
<p class="advice-copy">{advice_copy}</p>
</div>
{tags_html}
</div>
</div>
</div>
""", unsafe_allow_html=True)