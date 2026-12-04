
import base64
import sys
from pathlib import Path

import streamlit as st

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from frontend.pages.login import render_login
from frontend.pages.signup import render_signup

HERO_IMAGE_PATH = ROOT_DIR / "assets" / "safesense_hero.png"

st.set_page_config(
    page_title="SafeSense AI | Your Safety, Our Priority",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

if "ss_page" not in st.session_state:
    st.session_state.ss_page = "landing"

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

hero_image_data = None

if HERO_IMAGE_PATH.is_file():
    hero_image_data = base64.b64encode(
        HERO_IMAGE_PATH.read_bytes()
    ).decode("ascii")


# ---------------- GLOBAL THEME ----------------

st.markdown(
    """
<style>
:root {
  --ss-bg:#041923;
  --ss-panel:#06232e;
  --ss-panel2:#073a38;
  --ss-green:#00d6a0;
  --ss-mint:#65f4ce;
  --ss-border:#12615e;
  --ss-white:#f6fffd;
  --ss-muted:#b6d3d1;
}

[data-testid="stSidebar"],
[data-testid="stSidebarNav"],
[data-testid="stHeader"],
#MainMenu,
footer {
    display:none !important;
}

.stApp {
    background:var(--ss-bg);
    color:var(--ss-white);
}

[data-testid="stMainBlockContainer"] {
    width:100% !important;
    max-width:1600px !important;
    padding:8px 24px 5px !important;
}

div[data-testid="stVerticalBlock"] {
    gap:0.35rem;
}

.ss-nav {
    height:38px;
    display:flex;
    align-items:center;
    justify-content:space-between;
    padding:0 2px 7px;
    margin-bottom:8px;
    border-bottom:1px solid #16404a;
}

.ss-brand {
    display:flex;
    align-items:center;
    gap:8px;
    font-size:19px;
    font-weight:900;
}

.ss-logo {
    width:30px;
    height:30px;
    display:grid;
    place-items:center;
    border-radius:9px;
    color:#fff;
    font-size:20px;
    background:linear-gradient(135deg,#00a879,#28e5b0);
    box-shadow:0 0 18px #00d6a044;
}

.ss-brand .ai {
    color:var(--ss-green);
}

.ss-navlinks {
    display:flex;
    align-items:center;
    gap:22px;
    color:#d8eeee;
    font-size:10px;
    font-weight:800;
}

.ss-safety {
    color:#6ef4cf;
    border:1px solid #17675e;
    background:#072b31;
    border-radius:20px;
    padding:6px 10px;
    letter-spacing:1px;
    font-size:9px;
}

.ss-hero {
    display:grid;
    grid-template-columns:.94fr 1.06fr;
    gap:13px;
    height:min(calc(100vh - 188px),530px);
    min-height:390px;
}

.ss-copy-panel {
    position:relative;
    overflow:hidden;
    box-sizing:border-box;
    height:100%;
    border:1px solid var(--ss-border);
    border-radius:20px;
    padding:clamp(22px,2.1vw,34px);
    background:
        radial-gradient(ellipse at 90% 10%,#087a6545,transparent 36%),
        radial-gradient(ellipse at 75% 100%,#00d6a01d,transparent 40%),
        linear-gradient(125deg,#061b29,#073632 100%);
    box-shadow:0 10px 30px #0002;
}

.ss-kicker {
    font-size:clamp(9px,.72vw,11px);
    letter-spacing:2px;
    font-weight:950;
    color:#46e5b5;
    text-transform:uppercase;
    margin-bottom:20px;
}

.ss-title {
    margin:0 0 18px;
    font-size:clamp(35px,3.15vw,54px);
    line-height:1.04;
    letter-spacing:-1.9px;
    font-weight:950;
    color:#fff;
}

.ss-title span {
    color:#20d9a4;
}

.ss-description {
    max-width:450px;
    margin:0;
    color:#c5dedb;
    font-size:clamp(12px,.98vw,15px);
    line-height:1.65;
}

.ss-tags {
    display:flex;
    flex-wrap:wrap;
    gap:6px;
    margin:20px 0;
}

.ss-tags span {
    border:1px solid #ffffff24;
    background:#ffffff0a;
    color:#d8eeeb;
    border-radius:22px;
    padding:7px 9px;
    font-size:9px;
}

.ss-image-panel {
    position:relative;
    isolation:isolate;
    overflow:hidden;
    height:100%;
    border-radius:20px;
    border:1px solid #14615d;
    background:radial-gradient(circle at 50% 50%,#075448,#041923 80%);
    animation:ss-border-glow 4s ease-in-out infinite;
}

.ss-hero-image {
    position:absolute;
    inset:0;
    width:100%;
    height:100%;
    object-fit:contain;
    object-position:center;
    display:block;
    z-index:0;
}

.ss-image-vignette {
    position:absolute;
    inset:0;
    z-index:1;
    pointer-events:none;
    background:linear-gradient(90deg,#04192322,transparent 20%,transparent 80%,#04192322);
}

.ss-light-sweep {
    position:absolute;
    inset:-35%;
    z-index:2;
    pointer-events:none;
    background:linear-gradient(112deg,transparent 42%,#00ffdc08 46%,#7dffe044 50%,#00ffdc08 54%,transparent 58%);
    transform:translateX(-75%) rotate(7deg);
    animation:ss-sweep 7s ease-in-out infinite;
}

.ss-glow-wash {
    position:absolute;
    inset:0;
    z-index:2;
    pointer-events:none;
    background:radial-gradient(ellipse at 50% 50%,#00ffc51a,transparent 43%);
    animation:ss-wash 3.2s ease-in-out infinite;
}

.ss-particle {
    position:absolute;
    z-index:3;
    width:5px;
    height:5px;
    border-radius:50%;
    background:#a8fff0;
    box-shadow:0 0 8px 3px #00ffd080;
    animation:ss-particle 4s ease-in-out infinite;
}

.ss-p1 {left:12%;top:21%}
.ss-p2 {left:77%;top:14%;animation-delay:-1.4s}
.ss-p3 {left:86%;top:65%;animation-delay:-2.2s}
.ss-p4 {left:26%;top:79%;animation-delay:-.8s}
.ss-p5 {left:56%;top:28%;animation-delay:-2.7s}
.ss-p6 {left:64%;top:87%;animation-delay:-1.8s}

.ss-metrics {
    display:grid;
    grid-template-columns:repeat(4,1fr);
    margin-top:8px;
    padding:8px 3px;
    border:1px solid #145057;
    border-radius:12px;
    background:linear-gradient(100deg,#061f2b,#082b32);
}

.ss-metric {
    text-align:center;
    border-right:1px solid #ffffff12;
}

.ss-metric:last-child {
    border-right:0;
}

.ss-metric strong {
    display:block;
    color:#21e5b0;
    font-size:clamp(17px,1.3vw,23px);
    font-weight:950;
}

.ss-metric small {
    display:block;
    color:#d2e7e4;
    font-size:9px;
    margin-top:4px;
}

.ss-footer {
    margin-top:12px;
    text-align:center;
    color:#7eaaa9;
    font-size:10px;
}

.stButton>button {
    min-height:45px;
    border-radius:9px !important;
    font-size:13px !important;
    font-weight:850 !important;
    transition:transform .18s ease,box-shadow .18s ease !important;
}

.stButton>button:hover {
    transform:translateY(-2px);
    box-shadow:0 0 18px #00d6a02e;
}

.stButton>button[kind="primary"] {
    background:#00b98b !important;
    border:1px solid #28e9b8 !important;
    color:#fff !important;
}

.ss-login-panel {
    border:1px solid #14615d;
    border-radius:18px;
    padding:22px;
    background:linear-gradient(120deg,#061b29,#073632);
}

@keyframes ss-sweep {
    0%,12% {transform:translateX(-75%) rotate(7deg)}
    80%,100% {transform:translateX(75%) rotate(7deg)}
}

@keyframes ss-wash {
    0%,100% {opacity:.35}
    50% {opacity:1}
}

@keyframes ss-particle {
    0%,100% {transform:translate(0,0) scale(.7);opacity:.35}
    50% {transform:translate(8px,-13px) scale(1.3);opacity:1}
}

@keyframes ss-border-glow {
    0%,100% {border-color:#14615d;box-shadow:0 0 10px #00e8b515}
    50% {border-color:#1cb99b;box-shadow:0 0 24px #00e8b535}
}

@media(max-width:900px) {
    [data-testid="stMainBlockContainer"] {
        padding:10px 14px !important;
    }

    .ss-navlinks {
        display:none;
    }

    .ss-hero {
        grid-template-columns:1fr;
        height:auto;
        min-height:0;
    }

    .ss-copy-panel {
        min-height:340px;
    }

    .ss-image-panel {
        height:390px;
    }

    .ss-title {
        font-size:clamp(36px,8vw,52px);
    }

    .ss-metrics {
        grid-template-columns:repeat(2,1fr);
        gap:12px;
    }
}

@media(prefers-reduced-motion:reduce) {
    *,*:before,*:after {
        animation:none !important;
        transition:none !important;
    }
}
</style>
""",
    unsafe_allow_html=True,
)


# ---------------- BRAND NAVIGATION ----------------

def render_brand():
    st.markdown(
        """
        <div class="ss-nav">
          <div class="ss-brand">
            <div class="ss-logo">⬡</div>
            <div>SafeSense <span class="ai">AI</span></div>
          </div>
          <div class="ss-navlinks">
            <span>How it works</span>
            <span>Features</span>
            <span>For Restaurants</span>
            <span>Contact</span>
          </div>
          <div class="ss-safety">● SAFETY FIRST</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------- LANDING PAGE ----------------


def render_landing():
    render_brand()

    if hero_image_data:
        image_markup = (
            f'<img class="ss-hero-image" '
            f'src="data:image/png;base64,{hero_image_data}" '
            'alt="SafeSense AI safety illustration">'
        )
    else:
        image_markup = (
            '<div style="position:absolute;inset:0;display:grid;'
            'place-items:center;color:white;padding:24px;text-align:center">'
            'Image not found: assets/safesense_hero.png'
            '</div>'
        )

    landing_html = f"""
    <div class="ss-hero">
      <section class="ss-copy-panel">
        <div class="ss-kicker">
          AI-powered consumer safety platform
        </div>

        <h1 class="ss-title">
          Your Safety.<br>Our <span>Priority.</span>
        </h1>

        <p class="ss-description">
          Trusted information for food, medicines, cosmetics
          and safer dining — all in one place.
        </p>

        <div class="ss-tags">
          <span>✦ Consumer focused</span>
          <span>✦ AI-powered analysis</span>
          <span>✦ Made for India</span>
        </div>
      </section>

      <section class="ss-image-panel">
        {image_markup}
        <div class="ss-image-vignette"></div>
        <div class="ss-light-sweep"></div>
        <div class="ss-glow-wash"></div>
        <span class="ss-particle ss-p1"></span>
        <span class="ss-particle ss-p2"></span>
        <span class="ss-particle ss-p3"></span>
        <span class="ss-particle ss-p4"></span>
        <span class="ss-particle ss-p5"></span>
        <span class="ss-particle ss-p6"></span>
      </section>
    </div>

    <div class="ss-metrics">
      <div class="ss-metric">
        <strong>1M+</strong><small>Products Analysed</small>
      </div>
      <div class="ss-metric">
        <strong>50K+</strong><small>Consumers Helped</small>
      </div>
      <div class="ss-metric">
        <strong>10K+</strong><small>Complaints Resolved</small>
      </div>
      <div class="ss-metric">
        <strong>500+</strong><small>Restaurants Onboarded</small>
      </div>
    </div>
    """

    st.html(landing_html)

    _, center, _ = st.columns([1, 1.2, 1])

    with center:
        if st.button(
            "🔐 Login to SafeSense AI →",
            key="ss_landing_login",
            type="primary",
            use_container_width=True,
        ):
            st.session_state.ss_page = "login"
            st.rerun()

    st.html(
        '<div class="ss-footer">'
        'SafeSense AI · Food & Consumer Product Safety Platform'
        '</div>'
    )

# ---------------- PAGE ROUTING ----------------

if st.session_state.ss_page == "login":
    render_login()

elif st.session_state.ss_page == "signup":
    render_brand()
    render_signup()

else:
    render_landing()
