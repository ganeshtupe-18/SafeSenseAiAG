
"""Reusable UI components for SafeSense AI."""

import streamlit as st

from shared.theme.colors import COLORS


def page_header(title, subtitle=None, eyebrow=None):
    """Render a consistent page heading."""
    if eyebrow:
        st.caption(eyebrow.upper())

    st.title(title)

    if subtitle:
        st.caption(subtitle)


def section_header(title, description=None):
    """Render a consistent section heading."""
    st.subheader(title)

    if description:
        st.caption(description)


def status_badge(label, status="info"):
    """Render a colored status label."""
    color_map = {
        "success": (COLORS["success"], COLORS["success_bg"]),
        "warning": (COLORS["warning"], COLORS["warning_bg"]),
        "danger": (COLORS["danger"], COLORS["danger_bg"]),
        "info": (COLORS["info"], COLORS["info_bg"]),
    }

    foreground, background = color_map.get(
        status, color_map["info"]
    )

    st.markdown(
        f"""
        <span style="
            display:inline-block;
            padding:5px 11px;
            border-radius:999px;
            background:{background};
            color:{foreground};
            font-size:0.82rem;
            font-weight:650;
            border:1px solid {foreground}25;
        ">{label}</span>
        """,
        unsafe_allow_html=True,
    )


def info_card(title, description, icon="🛡️"):
    """Render a simple informational card."""
    st.markdown(
        f"""
        <div style="
            background:{COLORS['surface']};
            border:1px solid {COLORS['border']};
            border-radius:16px;
            padding:20px;
            min-height:125px;
            box-shadow:0 4px 18px {COLORS['shadow']};
        ">
            <div style="font-size:1.5rem;margin-bottom:8px">
                {icon}
            </div>
            <div style="
                color:{COLORS['text']};
                font-size:1rem;
                font-weight:700;
                margin-bottom:6px;
            ">{title}</div>
            <div style="
                color:{COLORS['text_secondary']};
                font-size:0.9rem;
                line-height:1.5;
            ">{description}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
