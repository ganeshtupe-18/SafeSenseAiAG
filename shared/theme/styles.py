
"""Global Streamlit styling for SafeSense AI."""

import streamlit as st

from shared.theme.colors import COLORS


def apply_global_styles():
    c = COLORS

    st.markdown(
        f"""
        <style>
        /* ---------- App foundation ---------- */
        :root {{
            --ss-navy: {c["navy"]};
            --ss-emerald: {c["emerald"]};
            --ss-bg: {c["background"]};
            --ss-surface: {c["surface"]};
            --ss-text: {c["text"]};
            --ss-border: {c["border"]};
        }}

        html, body, [class*="css"] {{
            font-family: Inter, "Segoe UI", Arial, sans-serif;
        }}

        .stApp {{
            background: var(--ss-bg);
            color: var(--ss-text);
        }}

        [data-testid="stHeader"] {{
            background: rgba(242, 246, 250, 0.92);
        }}

        [data-testid="stMainBlockContainer"] {{
            padding-top: 1.8rem;
            padding-bottom: 2.5rem;
            max-width: 1500px;
        }}

        /* ---------- Sidebar ---------- */
        [data-testid="stSidebar"] {{
            background: linear-gradient(
                180deg,
                {c["sidebar"]} 0%,
                {c["dark_teal"]} 100%
            );
            border-right: 1px solid rgba(255,255,255,0.08);
        }}

        [data-testid="stSidebar"] > div:first-child {{
            padding-top: 1.2rem;
        }}

        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] p {{
            color: {c["text_on_dark"]};
        }}

        [data-testid="stSidebar"] [data-testid="stCaptionContainer"] {{
            color: {c["text_muted_on_dark"]};
        }}

        [data-testid="stSidebar"] hr {{
            border-color: rgba(255,255,255,0.15);
        }}

        /* ---------- Typography ---------- */
        h1, h2, h3, h4 {{
            color: {c["text"]};
            font-weight: 700;
            letter-spacing: -0.025em;
        }}

        h1 {{
            font-size: clamp(1.8rem, 3vw, 2.5rem);
        }}

        p, li {{
            line-height: 1.65;
        }}

        /* ---------- Buttons ---------- */
        .stButton > button,
        .stFormSubmitButton > button {{
            background: {c["emerald"]};
            color: #FFFFFF;
            border: 1px solid {c["emerald"]};
            border-radius: 10px;
            min-height: 42px;
            font-weight: 600;
            padding: 0.55rem 1rem;
            transition: background 160ms ease, transform 160ms ease;
        }}

        .stButton > button:hover,
        .stFormSubmitButton > button:hover {{
            background: {c["emerald_hover"]};
            color: #FFFFFF;
            border-color: {c["emerald_hover"]};
            transform: translateY(-1px);
        }}

        .stButton > button:focus,
        .stFormSubmitButton > button:focus {{
            box-shadow: 0 0 0 3px rgba(7,134,95,0.2);
        }}

        /* ---------- Inputs ---------- */
        [data-testid="stTextInput"] input,
        [data-testid="stNumberInput"] input,
        [data-testid="stDateInput"] input,
        [data-testid="stTextArea"] textarea {{
            background: {c["surface"]};
            color: {c["text"]};
            border: 1px solid {c["border_strong"]};
            border-radius: 10px;
        }}

        [data-testid="stSelectbox"] [data-baseweb="select"] > div,
        [data-testid="stMultiSelect"] [data-baseweb="select"] > div {{
            background: {c["surface"]};
            border-radius: 10px;
            border-color: {c["border"]};
        }}

        /* ---------- Cards and metrics ---------- */
        [data-testid="stMetric"] {{
            background: {c["surface"]};
            border: 1px solid {c["border"]};
            border-radius: 16px;
            padding: 18px 20px;
            box-shadow: 0 4px 18px {c["shadow"]};
        }}

        [data-testid="stMetricLabel"] {{
            color: {c["text_secondary"]};
            font-weight: 500;
        }}

        [data-testid="stMetricValue"] {{
            color: {c["text"]};
            font-weight: 750;
        }}

        [data-testid="stVerticalBlockBorderWrapper"] {{
            border-radius: 16px;
        }}

        div[data-testid="stAlert"] {{
            border-radius: 12px;
        }}

        /* ---------- Tabs ---------- */
        .stTabs [data-baseweb="tab-list"] {{
            gap: 8px;
            border-bottom: 1px solid {c["border"]};
        }}

        .stTabs [data-baseweb="tab"] {{
            border-radius: 9px 9px 0 0;
            padding: 10px 16px;
        }}

        .stTabs [aria-selected="true"] {{
            color: {c["emerald"]};
        }}

        /* ---------- Links and focus ---------- */
        a {{
            color: {c["emerald"]};
        }}

        :focus-visible {{
            outline: 2px solid {c["emerald"]};
            outline-offset: 2px;
        }}

        /* ---------- Responsive ---------- */
        @media (max-width: 768px) {{
            [data-testid="stMainBlockContainer"] {{
                padding: 1rem 1rem 2rem;
            }}

            [data-testid="stMetric"] {{
                padding: 12px;
            }}
        }}

        @media (prefers-reduced-motion: reduce) {{
            *, *::before, *::after {{
                animation-duration: 0.01ms !important;
                transition-duration: 0.01ms !important;
            }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )
