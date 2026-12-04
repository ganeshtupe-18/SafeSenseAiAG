from pathlib import Path
import base64
import streamlit as st


def render_animated_hero():
    root = Path(__file__).resolve().parents[2]
    image_path = root / "assets" / "safesense_hero.png"

    if not image_path.exists():
        st.error(f"Hero image not found: {image_path}")
        return

    image_data = base64.b64encode(image_path.read_bytes()).decode("utf-8")

    st.markdown(
        """
        <style>
        .ss-hero-art {
            position: relative;
            width: 100%;
            overflow: hidden;
            border-radius: 20px;
            isolation: isolate;
            background: #031721;
            border: 1px solid rgba(0, 238, 196, .45);
            box-shadow: 0 0 22px rgba(0, 225, 190, .12);
            animation: ss-border-glow 4s ease-in-out infinite;
        }

        .ss-hero-art img {
            display: block;
            width: 100%;
            height: auto;
            position: relative;
            z-index: 0;
            transition: filter .45s ease, transform .65s ease;
        }

        .ss-hero-art:hover img {
            filter: brightness(1.08) saturate(1.08);
            transform: scale(1.015);
        }

        .ss-hero-art::before {
            content: "";
            position: absolute;
            inset: -40%;
            z-index: 1;
            pointer-events: none;
            background: linear-gradient(
                115deg,
                transparent 38%,
                rgba(0, 255, 213, .03) 44%,
                rgba(76, 255, 220, .24) 50%,
                rgba(0, 255, 213, .03) 56%,
                transparent 62%
            );
            transform: translateX(-65%) rotate(8deg);
            animation: ss-light-sweep 6s ease-in-out infinite;
        }

        .ss-hero-art::after {
            content: "";
            position: absolute;
            inset: 0;
            z-index: 1;
            pointer-events: none;
            background:
                radial-gradient(circle at 50% 48%,
                    rgba(0, 255, 190, .17), transparent 24%),
                radial-gradient(circle at 50% 48%,
                    transparent 28%, rgba(0, 255, 210, .10) 29%,
                    transparent 30%, transparent 35%,
                    rgba(0, 255, 210, .08) 36%, transparent 37%);
            background-size: 100% 100%;
            animation: ss-shield-pulse 3.2s ease-in-out infinite;
        }

        .ss-particle {
            position: absolute;
            z-index: 2;
            pointer-events: none;
            width: 5px;
            height: 5px;
            border-radius: 50%;
            background: #7ffff0;
            box-shadow: 0 0 9px 3px rgba(0, 255, 213, .65);
            animation: ss-particle-float 4s ease-in-out infinite;
        }

        .ss-p1 { top: 18%; left: 17%; }
        .ss-p2 { top: 12%; left: 73%; animation-delay: -1s; }
        .ss-p3 { top: 55%; left: 82%; animation-delay: -2s; }
        .ss-p4 { top: 78%; left: 32%; animation-delay: -3s; }
        .ss-p5 { top: 39%; left: 58%; animation-delay: -1.5s; }

        @keyframes ss-light-sweep {
            0%, 15% { transform: translateX(-65%) rotate(8deg); }
            75%, 100% { transform: translateX(65%) rotate(8deg); }
        }

        @keyframes ss-shield-pulse {
            0%, 100% { opacity: .35; }
            50% { opacity: .9; }
        }

        @keyframes ss-particle-float {
            0%, 100% { transform: translate(0, 0) scale(.75); opacity: .45; }
            50% { transform: translate(9px, -16px) scale(1.35); opacity: 1; }
        }

        @keyframes ss-border-glow {
            0%, 100% {
                box-shadow: 0 0 16px rgba(0, 225, 190, .10);
                border-color: rgba(0, 238, 196, .35);
            }
            50% {
                box-shadow: 0 0 30px rgba(0, 225, 190, .24);
                border-color: rgba(0, 255, 213, .75);
            }
        }

        @media (prefers-reduced-motion: reduce) {
            .ss-hero-art, .ss-hero-art::before,
            .ss-hero-art::after, .ss-particle {
                animation: none !important;
            }
            .ss-hero-art img { transition: none; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""
        <div class="ss-hero-art">
            <img src="data:image/png;base64,{image_data}"
                 alt="SafeSense AI food, medicine and consumer safety illustration">
            <span class="ss-particle ss-p1"></span>
            <span class="ss-particle ss-p2"></span>
            <span class="ss-particle ss-p3"></span>
            <span class="ss-particle ss-p4"></span>
            <span class="ss-particle ss-p5"></span>
        </div>
        """,
        unsafe_allow_html=True,
    )