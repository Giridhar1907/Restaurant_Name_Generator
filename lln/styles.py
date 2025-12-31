import streamlit as st

def load_styles():
    st.markdown("""
    <style>
    /* ================= BASE ================= */
    /* ===== Streamlit Top Bar ===== */
    header[data-testid="stHeader"] {
        background: linear-gradient(90deg, #eef2ff, #f8fafc);
        box-shadow: none;
        border-bottom: 1px solid #e5e7eb;
    }
    
    /* Remove default padding gap below header */
    section[data-testid="stAppViewContainer"] {
        padding-top: 0px;
    }

    
    .stApp {
        background: radial-gradient(circle at top, #eef2ff, #f8fafc);
        font-family: Inter, system-ui, -apple-system, sans-serif;
        color: #0f172a;
    }

    html, body, p, span, div, label {
        color: #0f172a;
    }

    /* ================= CONTAINER ================= */
    .container {
        max-width: 760px;
        margin: 80px auto 60px auto;
        padding: 48px;
        background: rgba(255, 255, 255, 0.75);
        backdrop-filter: blur(18px);
        border-radius: 28px;
        box-shadow:
            0 40px 80px rgba(15, 23, 42, 0.08),
            inset 0 1px 0 rgba(255,255,255,0.6);
        animation: fadeUp 0.6s ease-out;
    }

    @keyframes fadeUp {
        from {
            opacity: 0;
            transform: translateY(12px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    /* ================= HEADER ================= */
    .header {
        text-align: center;
        margin-bottom: 42px;
    }

    .header h1 {
        font-size: 44px;
        font-weight: 750;
        letter-spacing: -0.5px;
        margin-bottom: 8px;
        background: linear-gradient(90deg, #2563eb, #7c3aed);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .header p {
        font-size: 16px;
        color: #475569;
    }

    /* ================= SELECTBOX ================= */
    div[data-baseweb="select"] > div {
        background-color: #ffffff !important;
        border: 1.5px solid #e5e7eb !important;
        border-radius: 16px !important;
        min-height: 54px;
        transition: border-color 0.2s ease, box-shadow 0.2s ease;
    }

    div[data-baseweb="select"]:focus-within > div {
        border-color: #2563eb !important;
        box-shadow: 0 0 0 4px rgba(37,99,235,0.15);
    }

    div[data-baseweb="select"] span {
        font-size: 16px;
        color: #0f172a !important;
    }

        /* Dropdown container */
    ul[role="listbox"] {
        background-color: #ffffff !important;
        border-radius: 16px !important;
        box-shadow: 0 30px 60px rgba(0,0,0,0.12);
        animation: fadeUp 0.25s ease-out;
    }
    
    /* Each option row */
    li[role="option"] {
        background-color: #ffffff !important;
        color: #0f172a !important;
    }
    
    /* Hover state */
    li[role="option"]:hover {
        background-color: #f1f5f9 !important;
        color: #0f172a !important;
    }
    
    /* Selected item */
    li[aria-selected="true"] {
        background-color: #e0e7ff !important;
        color: #0f172a !important;
    }


    li[role="option"] {
        padding: 12px 16px;
        font-size: 15px;
        color: #0f172a !important;
    }

    li[role="option"]:hover {
        background-color: #f1f5f9 !important;
    }

    li[aria-selected="true"] {
        background-color: #e0e7ff !important;
        font-weight: 500;
    }

    /* ================= BUTTON ================= */
    .stButton > button {
        background: linear-gradient(135deg, #2563eb, #4f46e5);
        color: white;
        font-size: 16px;
        padding: 14px 30px;
        border-radius: 16px;
        border: none;
        height: 54px;
        font-weight: 600;
        transition: transform 0.15s ease, box-shadow 0.15s ease;
        box-shadow: 0 12px 30px rgba(37,99,235,0.35);
    }

    .stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 18px 40px rgba(37,99,235,0.45);
    }

    /* ================= CARD ================= */
    .card {
        margin-top: 40px;
        padding: 32px;
        background: #ffffff;
        border-radius: 24px;
        box-shadow: 0 30px 60px rgba(15,23,42,0.1);
        animation: fadeUp 0.5s ease-out;
    }

    .restaurant {
        font-size: 36px;
        font-weight: 700;
        margin-bottom: 10px;
        letter-spacing: -0.3px;
    }

    .menu-label {
        font-size: 12px;
        letter-spacing: 2px;
        text-transform: uppercase;
        color: #64748b;
        margin-bottom: 20px;
    }

    .menu-item {
        font-size: 16px;
        padding: 12px 0;
        border-bottom: 1px solid #e5e7eb;
        animation: fadeUp 0.3s ease-out;
    }

    .menu-item:last-child {
        border-bottom: none;
    }
    </style>
    """, unsafe_allow_html=True)
