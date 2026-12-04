"""SafeSense AI - Futuristic Glassmorphism Login Page."""

import os
import textwrap

import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv(".env")

FIREBASE_API_KEY = os.getenv("FIREBASE_API_KEY", "").strip()
API_BASE_URL = os.getenv(
    "API_BASE_URL",
    "http://127.0.0.1:8000",
).rstrip("/")


def _firebase_error_message(data):
    error = data.get("error", {}).get("message", "LOGIN_FAILED")

    messages = {
        "INVALID_PASSWORD": "Incorrect email or password.",
        "INVALID_LOGIN_CREDENTIALS": "Incorrect email or password.",
        "EMAIL_NOT_FOUND": "No account found with this email address.",
        "USER_DISABLED": "Your account has been disabled. Contact support.",
        "TOO_MANY_ATTEMPTS_TRY_LATER": (
            "Too many unsuccessful attempts. Please wait and try again."
        ),
        "EMAIL_NOT_VERIFIED": "Please verify your email address first.",
    }

    return messages.get(
        error,
        f"Firebase Error Code: {error}",
    )


def _authenticate(email, password):
    """Authenticate with Firebase, then verify the ID token with FastAPI."""

    if not FIREBASE_API_KEY:
        return False, "Firebase API key is missing from the .env file."

    firebase_url = (
        "https://identitytoolkit.googleapis.com/"
        "v1/accounts:signInWithPassword"
    )

    response = requests.post(
        firebase_url,
        params={"key": FIREBASE_API_KEY},
        json={
            "email": email,
            "password": password,
            "returnSecureToken": True,
        },
        timeout=20,
    )

    try:
        data = response.json()
    except ValueError:
        data = {}

    if response.status_code != 200:
        return False, _firebase_error_message(data)

    id_token = data.get("idToken")
    refresh_token = data.get("refreshToken")
    user_email = data.get("email", email)

    if not id_token:
        return False, "Firebase did not return an authentication token."

    verify_response = requests.get(
        f"{API_BASE_URL}/api/v1/auth/me",
        headers={"Authorization": f"Bearer {id_token}"},
        timeout=20,
    )

    try:
        verified_data = verify_response.json()
    except ValueError:
        verified_data = {}

    if verify_response.status_code != 200:
        detail = verified_data.get("detail")
        return False, str(
            detail or "Backend token verification failed."
        )

    user_info = verified_data.get("user", {})

    return True, {
        "id_token": id_token,
        "refresh_token": refresh_token,
        "email": user_email,
        "user_info": user_info,
    }


def render_login():

    # ---------------------------------------------------------
    # DESIGN / THEME
    # ---------------------------------------------------------

    st.markdown(
        """
        <style>
        .stApp {
            background:
                radial-gradient(
                    circle at 15% 20%,
                    rgba(0,210,170,.12),
                    transparent 35%
                ),
                radial-gradient(
                    circle at 85% 75%,
                    rgba(0,150,255,.10),
                    transparent 35%
                ),
                linear-gradient(135deg,#04191f,#061f29,#04161e);
            color: #f2fffc;
        }

        #MainMenu, footer {
            visibility: hidden;
        }

        header[data-testid="stHeader"] {
            background: transparent;
        }

        .stApp::before {
            content: "";
            position: fixed;
            width: 450px;
            height: 450px;
            top: -150px;
            left: -100px;
            background: radial-gradient(
                circle,
                rgba(0,220,175,.13),
                transparent 70%
            );
            filter: blur(30px);
            animation: floatGlow 9s ease-in-out infinite alternate;
            pointer-events: none;
            z-index: 0;
        }

        @keyframes floatGlow {
            from { transform: translate(0,0); }
            to { transform: translate(150px,100px); }
        }

        @keyframes fadeUp {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }

        @keyframes pulse {
            0%,100% { box-shadow: 0 0 10px rgba(0,220,175,.2); }
            50% { box-shadow: 0 0 28px rgba(0,220,175,.5); }
        }

        .brand-header {
            padding: 18px 5px 28px;
            animation: fadeUp .8s ease;
        }

        .brand-logo {
            font-size: 35px;
            font-weight: 850;
            letter-spacing: -1.5px;
            background: linear-gradient(
                90deg,#00e5b0,#00c9d8,#8df9d7
            );
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .brand-subtitle {
            color: #9dbeb9;
            font-size: 12px;
            letter-spacing: 2px;
            margin-top: 6px;
        }

        .glass-card {
            background: rgba(12,48,53,.58);
            border: 1px solid rgba(63,208,183,.30);
            border-radius: 22px;
            padding: 28px;
            backdrop-filter: blur(22px);
            box-shadow:
                0 15px 50px rgba(0,0,0,.28),
                inset 0 1px 1px rgba(255,255,255,.06);
            animation: fadeUp .9s ease;
        }

        .login-title {
            font-size: 32px;
            font-weight: 800;
            color: #f0fffb;
            letter-spacing: -1px;
        }

        .login-description {
            color: #a6c7c0;
            font-size: 14px;
            margin-top: 8px;
            line-height: 1.7;
        }

        .secure-label {
            display: inline-block;
            padding: 7px 12px;
            border-radius: 30px;
            background: rgba(0,220,175,.10);
            border: 1px solid rgba(0,220,175,.30);
            color: #56e9c4;
            font-size: 11px;
            letter-spacing: 1px;
            margin-bottom: 18px;
        }

        .ai-panel {
            background: linear-gradient(
                145deg,
                rgba(8,51,57,.75),
                rgba(5,29,43,.85)
            );
            border: 1px solid rgba(45,205,178,.32);
            border-radius: 22px;
            padding: 28px;
            backdrop-filter: blur(18px);
            animation: fadeUp 1.1s ease;
            height: 100%;
        }

        .ai-icon {
            font-size: 55px;
            text-align: center;
            margin: 12px 0 18px;
            animation: pulse 4s infinite;
        }

        .ai-heading {
            text-align: center;
            font-size: 23px;
            font-weight: 800;
            color: #eafff8;
        }

        .ai-text {
            text-align: center;
            color: #a5c7bf;
            font-size: 13px;
            line-height: 1.7;
            margin: 12px 0 25px;
        }

        .feature {
            padding: 13px 12px;
            margin-top: 10px;
            border: 1px solid rgba(76,180,162,.17);
            border-radius: 10px;
            background: rgba(14,72,68,.28);
            color: #c8e9df;
            font-size: 13px;
            transition: all .3s ease;
        }

        .feature:hover {
            background: rgba(0,190,153,.12);
            border-color: #00cfa9;
            transform: translateX(5px);
        }

        .security-status {
            margin-top: 25px;
            padding: 13px;
            border-radius: 10px;
            background: rgba(0,210,150,.08);
            border: 1px solid rgba(0,210,150,.25);
            color: #64e9bf;
            font-size: 12px;
            text-align: center;
        }

        .login-footer {
            text-align: center;
            color: #72928d;
            font-size: 11px;
            margin-top: 24px;
            line-height: 1.8;
        }

        div[data-testid="stTextInput"] label,
        div[data-testid="stSelectbox"] label {
            color: #d7eee8 !important;
            font-weight: 650 !important;
        }

        div[data-testid="stTextInput"] input {
            background: rgba(5,30,36,.90) !important;
            border: 1px solid #285b5b !important;
            border-radius: 10px !important;
            color: #ffffff !important;
            min-height: 46px !important;
        }

        div[data-testid="stTextInput"] input::placeholder {
            color: #9db9b4 !important;
        }

        div[data-testid="stTextInput"] input:focus {
            border: 1px solid #00ddb0 !important;
            box-shadow: 0 0 12px rgba(0,221,176,.18) !important;
        }

        div[data-testid="stCheckbox"] label {
            color: #b6d3cc !important;
            font-size: 13px !important;
        }

        div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
            background: rgba(5,30,36,.90) !important;
            border: 1px solid #285b5b !important;
            color: #ffffff !important;
            border-radius: 10px !important;
        }

        div[data-testid="stSelectbox"] * {
            color: #ffffff;
        }

        div[data-testid="stButton"] button,
        div[data-testid="stFormSubmitButton"] button {
            width: 100%;
            min-height: 47px;
            background: linear-gradient(
                100deg,#00b991,#00d6bd,#00b7c9
            ) !important;
            color: #032b28 !important;
            border: 1px solid rgba(0,230,190,.35) !important;
            border-radius: 10px !important;
            font-size: 14px !important;
            font-weight: 800 !important;
            transition: all .3s ease;
        }

        div[data-testid="stButton"] button p,
        div[data-testid="stFormSubmitButton"] button p {
            color: #032b28 !important;
            font-weight: 800 !important;
        }

        div[data-testid="stButton"] button:hover,
        div[data-testid="stFormSubmitButton"] button:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(0,220,175,.25);
        }

        @media(max-width: 768px) {
            .brand-logo { font-size: 28px; }
            .glass-card { padding: 20px; }
            .login-title { font-size: 26px; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # ---------------------------------------------------------
    # BRAND HEADER
    # ---------------------------------------------------------

    st.html(
        textwrap.dedent(
            """
            <div class="brand-header">
                <div class="brand-logo">◈ SafeSense AI</div>
                <div class="brand-subtitle">
                    INTELLIGENT SAFETY ECOSYSTEM
                </div>
            </div>
            """
        )
    )

    # ---------------------------------------------------------
    # SPLIT SCREEN
    # ---------------------------------------------------------

    left, right = st.columns([1.05, 0.95], gap="large")

    # ---------------------------------------------------------
    # LOGIN FORM
    # ---------------------------------------------------------

    with left:

        st.html(
            textwrap.dedent(
                """
                <div class="glass-card">
                    <div class="secure-label">
                        ◉ SECURE AUTHENTICATION
                    </div>
                    <div class="login-title">Welcome Back.</div>
                    <div class="login-description">
                        Sign in to your SafeSense AI account and
                        continue your intelligent safety journey.
                    </div>
                </div>
                """
            )
        )

        with st.form("safesense_login_form"):

            account_type = st.selectbox(
                "Login As",
                ["General User", "Restaurant Owner", "Admin"],
                key="login_account_type",
            )

            email = st.text_input(
                "Email Address",
                placeholder="Enter your registered email",
                key="login_email",
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password",
                key="login_password",
            )

            remember = st.checkbox(
                "Remember me",
                key="login_remember",
            )

            submitted = st.form_submit_button(
                "Sign In  →",
                use_container_width=True,
            )

        if submitted:

            clean_email = email.strip().lower()

            if not clean_email or not password:
                st.error("Please enter your email and password.")

            elif not FIREBASE_API_KEY:
                st.error("Firebase API key is missing in .env.")

            else:

                with st.spinner("Establishing secure connection..."):

                    try:
                        success, result = _authenticate(
                            clean_email,
                            password,
                        )

                        if not success:
                            st.error(result)

                        else:
                            st.session_state["authenticated"] = True
                            st.session_state["firebase_id_token"] = (
                                result["id_token"]
                            )
                            st.session_state["refresh_token"] = (
                                result["refresh_token"]
                            )
                            st.session_state["user_email"] = (
                                result["email"]
                            )
                            st.session_state["user_info"] = (
                                result["user_info"]
                            )
                            st.session_state["selected_login_role"] = (
                                account_type
                            )
                            st.session_state["remember_me"] = remember

                            st.success(
                                "Welcome back to SafeSense AI!"
                            )

                            st.info(
                                "Login successful. Dashboard integration "
                                "is the next step."
                            )

                    except requests.exceptions.ConnectionError:
                        st.error(
                            "Backend connection failed. Start FastAPI first."
                        )

                    except requests.exceptions.Timeout:
                        st.error(
                            "Connection timeout. Please try again."
                        )

                    except requests.exceptions.RequestException:
                        st.error(
                            "Unable to complete login. Please try again."
                        )

        # -----------------------------------------------------
        # FORGOT PASSWORD - EMAIL OTP
        # -----------------------------------------------------

        with st.expander("Forgot Password?"):

            reset_email = st.text_input(
                "Registered Email",
                key="reset_email",
                placeholder="Enter your registered email",
            )

            clean_reset_email = reset_email.strip().lower()

            if st.button(
                "Send OTP",
                key="send_password_reset",
            ):

                if not clean_reset_email:
                    st.warning("Please enter your registered email.")

                else:
                    try:
                        with st.spinner("Sending password reset OTP..."):
                            otp_response = requests.post(
                                f"{API_BASE_URL}/api/v1/auth/forgot-password/send-otp",
                                json={"email": clean_reset_email},
                                timeout=20,
                            )

                        try:
                            otp_data = otp_response.json()
                        except ValueError:
                            otp_data = {}

                        if otp_response.status_code == 200:
                            st.session_state["reset_otp_sent_email"] = clean_reset_email
                            st.session_state["reset_otp_verified"] = False
                            st.success(
                                otp_data.get(
                                    "message",
                                    "If an account exists, an OTP will be sent."
                                )
                            )
                        else:
                            st.error(
                                otp_data.get("detail", "Unable to send OTP. Please try again.")
                            )

                    except requests.exceptions.ConnectionError:
                        st.error("Backend connection failed. Start FastAPI first.")

                    except requests.exceptions.Timeout:
                        st.error("Request timed out. Please try again.")

                    except requests.exceptions.RequestException:
                        st.error("Unable to send OTP. Please try again.")

            # Show OTP verification only for the email to which OTP was requested.
            otp_sent_email = st.session_state.get("reset_otp_sent_email")

            if otp_sent_email and otp_sent_email == clean_reset_email:

                st.caption(f"Enter the 6-digit OTP sent to {otp_sent_email}.")

                if not st.session_state.get("reset_otp_verified", False):

                    reset_otp = st.text_input(
                        "Email OTP",
                        max_chars=6,
                        key="password_reset_otp",
                        placeholder="Enter 6-digit OTP",
                    )

                    if st.button(
                        "Verify OTP",
                        key="verify_password_reset_otp",
                    ):

                        if len(reset_otp.strip()) != 6 or not reset_otp.strip().isdigit():
                            st.warning("Please enter a valid 6-digit OTP.")

                        else:
                            try:
                                with st.spinner("Verifying OTP..."):
                                    verify_response = requests.post(
                                        f"{API_BASE_URL}/api/v1/auth/forgot-password/verify-otp",
                                        json={
                                            "email": otp_sent_email,
                                            "otp": reset_otp.strip(),
                                        },
                                        timeout=20,
                                    )

                                try:
                                    verify_data = verify_response.json()
                                except ValueError:
                                    verify_data = {}

                                if verify_response.status_code == 200:
                                    st.session_state["reset_otp_verified"] = True
                                    st.success("Email OTP verified successfully.")
                                    st.rerun()
                                else:
                                    st.error(
                                        verify_data.get("detail", "Invalid or expired OTP.")
                                    )

                            except requests.exceptions.ConnectionError:
                                st.error("Backend connection failed. Start FastAPI first.")

                            except requests.exceptions.Timeout:
                                st.error("Request timed out. Please try again.")

                            except requests.exceptions.RequestException:
                                st.error("Unable to verify OTP. Please try again.")

                # Show new password fields only after successful OTP verification.
                if st.session_state.get("reset_otp_verified", False):

                    st.success("Email verified. You can now set a new password.")

                    new_password = st.text_input(
                        "New Password",
                        type="password",
                        key="reset_new_password",
                        placeholder="Enter new password (minimum 8 characters)",
                    )

                    confirm_password = st.text_input(
                        "Confirm New Password",
                        type="password",
                        key="reset_confirm_password",
                        placeholder="Re-enter new password",
                    )

                    if st.button(
                        "Reset Password",
                        key="confirm_password_reset",
                    ):

                        if len(new_password) < 8:
                            st.warning("Password must contain at least 8 characters.")

                        elif new_password != confirm_password:
                            st.error("New password and confirm password do not match.")

                        else:
                            try:
                                with st.spinner("Updating your password..."):
                                    reset_response = requests.post(
                                        f"{API_BASE_URL}/api/v1/auth/forgot-password/reset",
                                        json={
                                            "email": otp_sent_email,
                                            "new_password": new_password,
                                            "confirm_password": confirm_password,
                                        },
                                        timeout=20,
                                    )

                                try:
                                    reset_data = reset_response.json()
                                except ValueError:
                                    reset_data = {}

                                if reset_response.status_code == 200:
                                    st.success(
                                        reset_data.get(
                                            "message",
                                            "Password reset successfully. Please login again."
                                        )
                                    )

                                    # Clear reset-only state after successful password update.
                                    for state_key in (
                                        "reset_otp_sent_email",
                                        "reset_otp_verified",
                                        "password_reset_otp",
                                        "reset_new_password",
                                        "reset_confirm_password",
                                    ):
                                        st.session_state.pop(state_key, None)

                                else:
                                    st.error(
                                        reset_data.get(
                                            "detail",
                                            "Unable to reset password. Please try again."
                                        )
                                    )

                            except requests.exceptions.ConnectionError:
                                st.error("Backend connection failed. Start FastAPI first.")

                            except requests.exceptions.Timeout:
                                st.error("Request timed out. Please try again.")

                            except requests.exceptions.RequestException:
                                st.error("Unable to reset password. Please try again.")

            elif otp_sent_email and otp_sent_email != clean_reset_email:
                st.info("You requested an OTP for a different email. Click Send OTP for this email.")

        # -----------------------------------------------------
        # SIGNUP NAVIGATION
        # -----------------------------------------------------

        if st.button(
            "Create a New Account  →",
            key="go_to_signup",
        ):
            st.session_state["ss_page"] = "signup"
            st.rerun()

        st.html(
            textwrap.dedent(
                """
                <div class="login-footer">
                    Protected by Authentication
                    <br><br>
                    © 2026 SafeSense AI. All rights reserved.
                </div>
                """
            )
        )

    # ---------------------------------------------------------
    # AI INFORMATION PANEL
    # ---------------------------------------------------------

    with right:

        st.html(
            textwrap.dedent(
                """
                <div class="ai-panel">

                    <div class="ai-icon">🛡️</div>

                    <div class="ai-heading">
                        Intelligence Meets Safety
                    </div>

                    <div class="ai-text">
                        Your AI-powered companion for smarter,
                        safer and more informed everyday decisions.
                    </div>

                    <div class="feature">
                        🥗 &nbsp; Food Safety Intelligence
                    </div>

                    <div class="feature">
                        💊 &nbsp; Medicine Safety Information
                    </div>

                    <div class="feature">
                        🧴 &nbsp; Cosmetics & Product Safety
                    </div>

                    <div class="feature">
                        📋 &nbsp; Smart Complaint Management
                    </div>

                    <div class="feature">
                        🏪 &nbsp; Restaurant Compliance
                    </div>

                    <div class="feature">
                        🤖 &nbsp; AI Safety Assistant
                    </div>

                    <div class="security-status">
                        ◉ &nbsp; SECURE PLATFORM
                        <br>
                        Firebase Authentication · Protected API
                    </div>

                </div>
                """
            )
        )


