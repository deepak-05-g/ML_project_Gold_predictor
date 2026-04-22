
import streamlit as st
import pickle
import numpy as np

st.set_page_config(page_title="GLD Predictor", layout="centered", page_icon="📈")

model = pickle.load(open("gld_model.pkl", "rb"))

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ── Reset & base ── */
*, *::before, *::after { box-sizing: border-box; margin: 0; }

[data-testid="stAppViewContainer"] {
    background: #f5f2ee;
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stHeader"] { background: transparent !important; }

.block-container {
    padding: 56px 24px 80px !important;
    max-width: 620px !important;
}

/* ── Hero banner ── */
.hero {
    text-align: center;
    margin-bottom: 40px;
}

.hero-eyebrow {
    display: inline-block;
    font-family: 'DM Sans', sans-serif;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    color: #b08d57;
    background: #fdf6ec;
    border: 1px solid #e8d9bf;
    border-radius: 100px;
    padding: 5px 14px;
    margin-bottom: 18px;
}

.hero-title {
    font-family: 'DM Serif Display', serif;
    font-size: 42px;
    font-weight: 400;
    color: #1a1410;
    line-height: 1.15;
    letter-spacing: -0.5px;
    margin-bottom: 14px;
}

.hero-title span {
    color: #b08d57;
}

.hero-sub {
    font-size: 15px;
    color: #6b5f52;
    font-weight: 400;
    line-height: 1.6;
    max-width: 420px;
    margin: 0 auto;
}

/* ── Main card (Streamlit's form block) ── */
[data-testid="stForm"] {
    background: #ffffff;
    border-radius: 20px !important;
    padding: 36px 40px 32px !important;
    border: 1px solid #ede8e0 !important;
    box-shadow: 0 2px 8px rgba(26,20,10,0.04), 0 12px 40px rgba(26,20,10,0.07) !important;
}

/* ── Section label ── */
.section-label {
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: #b08d57;
    margin-bottom: 20px;
    padding-bottom: 10px;
    border-bottom: 1px solid #ede8e0;
}

/* ── Input labels ── */
.stNumberInput label {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 12px !important;
    font-weight: 600 !important;
    letter-spacing: 1px !important;
    text-transform: uppercase !important;
    color: #3d3028 !important;
    margin-bottom: 6px !important;
}

/* ── Input fields ── */
input[type="number"] {
    background: #faf9f7 !important;
    border: 1.5px solid #e2d9ce !important;
    border-radius: 10px !important;
    color: #1a1410 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 16px !important;
    font-weight: 500 !important;
    padding: 14px 14px !important;
    height: 52px !important;
    line-height: normal !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
}

input[type="number"]:focus {
    border-color: #b08d57 !important;
    box-shadow: 0 0 0 3px rgba(176, 141, 87, 0.12) !important;
    background: #fff !important;
    outline: none !important;
}

input[type="number"]:hover {
    border-color: #c9a96e !important;
}

/* Push placeholder text well below the value so they never overlap */
input[type="number"]::placeholder {
    font-size: 10px !important;
    line-height: 3 !important;
    color: #c0b09a !important;
    opacity: 1 !important;
}

/* Remove number input spinners */
input[type="number"]::-webkit-inner-spin-button,
input[type="number"]::-webkit-outer-spin-button { opacity: 0.4; }

/* ── Column gap ── */
[data-testid="column"] { gap: 0 !important; }
.stColumns { gap: 16px !important; }

/* ── Divider ── */
.divider {
    border: none;
    border-top: 1px solid #ede8e0;
    margin: 28px 0;
}

/* ── Predict button ── */
.stButton > button {
    width: 100% !important;
    background: #1a1410 !important;
    color: #fff !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 14px !important;
    font-weight: 600 !important;
    letter-spacing: 1px !important;
    text-transform: uppercase !important;
    border: none !important;
    border-radius: 12px !important;
    height: 52px !important;
    cursor: pointer !important;
    transition: background 0.2s, transform 0.15s, box-shadow 0.2s !important;
    box-shadow: 0 4px 16px rgba(26,20,10,0.18) !important;
}

.stButton > button:hover {
    background: #2d2418 !important;
    box-shadow: 0 8px 28px rgba(26,20,10,0.28) !important;
    transform: translateY(-1px) !important;
}

.stButton > button:active {
    transform: translateY(0) !important;
    box-shadow: 0 2px 8px rgba(26,20,10,0.18) !important;
}

/* ── Result card ── */
.result-card {
    margin-top: 24px;
    border-radius: 16px;
    background: linear-gradient(145deg, #fdf6ec 0%, #faf2e4 100%);
    border: 1.5px solid #e8d9bf;
    padding: 32px 28px;
    text-align: center;
    animation: fadeUp 0.45s cubic-bezier(.22,1,.36,1) both;
}

@keyframes fadeUp {
    from { opacity: 0; transform: translateY(16px); }
    to   { opacity: 1; transform: translateY(0); }
}

.result-label {
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: #b08d57;
    margin-bottom: 10px;
}

.result-price {
    font-family: 'DM Serif Display', serif;
    font-size: 52px;
    font-weight: 400;
    color: #1a1410;
    letter-spacing: -1px;
    line-height: 1;
}

.result-unit {
    font-family: 'DM Serif Display', serif;
    font-size: 28px;
    color: #b08d57;
    vertical-align: super;
    margin-right: 2px;
}

.result-note {
    margin-top: 12px;
    font-size: 12px;
    color: #8a7a6a;
    font-weight: 400;
}

/* ── Footer ── */
.footer {
    text-align: center;
    margin-top: 32px;
    font-size: 12px;
    color: #a89880;
    letter-spacing: 0.3px;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, [data-testid="stToolbar"] { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-eyebrow">Market Intelligence</div>
    <div class="hero-title">Gold Price<br><span>Predictor</span></div>
    <div class="hero-sub">Enter current market indicators below to receive an AI-driven GLD price forecast.</div>
</div>
""", unsafe_allow_html=True)

# ── Card + Form ───────────────────────────────────────
with st.form("predict_form"):
    st.markdown('<div class="section-label">Market Indicators</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        SPX = st.number_input("SPX Index", value=0.0, format="%.2f")
        SLV = st.number_input("Silver (SLV)", value=0.0, format="%.2f")

    with col2:
        USO = st.number_input("Oil Price (USO)", value=0.0, format="%.2f")
        EUR_USD = st.number_input("EUR / USD", value=0.0, format="%.4f")

    st.markdown('<hr class="divider">', unsafe_allow_html=True)
    submit = st.form_submit_button("Run Prediction →")

if submit:
    prediction = model.predict([[SPX, USO, SLV, EUR_USD]])
    price = prediction[0]
    st.markdown(f"""
    <div class="result-card">
        <div class="result-label">Predicted GLD Price</div>
        <div class="result-price"><span class="result-unit">$</span>{price:.2f}</div>
        <div class="result-note">Estimate based on SPX · USO · SLV · EUR/USD inputs</div>
    </div>
    """, unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────
st.markdown('<div class="footer">Powered by a Random Forest model · For demonstration purposes only</div>', unsafe_allow_html=True)
