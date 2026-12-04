
import os
import re

import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv(".env")

API_BASE_URL = os.getenv(
    "API_BASE_URL",
    "http://127.0.0.1:8000"
).rstrip("/")


# =========================================================
# API HELPER
# =========================================================

def api_post(endpoint, payload):
    try:
        response = requests.post(
            f"{API_BASE_URL}/api/v1/auth/{endpoint}",
            json=payload,
            timeout=20,
        )

        try:
            data = response.json()
        except ValueError:
            data = {}

        if not response.ok:
            detail = data.get("detail") or data.get("message")

            if isinstance(detail, list):
                detail = "; ".join(
                    str(item.get("msg", item))
                    for item in detail
                )

            return False, str(
                detail or f"Request failed ({response.status_code})"
            )

        return True, data

    except requests.exceptions.ConnectionError:
        return False, "Backend server is not running."

    except requests.exceptions.Timeout:
        return False, "Request timed out. Please try again."

    except requests.exceptions.RequestException as exc:
        return False, str(exc)


# =========================================================
# SESSION STATE
# =========================================================

def initialize_signup_state():

    defaults = {
        "signup_otp_sent_email": "",
        "signup_verified_email": "",
        "signup_pending_name": "",
        "signup_pending_mobile": "",
        "signup_pending_role": "general_user",
        "signup_pending_password": "",
        "signup_account_created": False,
    }

    for key, value in defaults.items():

        if key not in st.session_state:
            st.session_state[key] = value


def clear_signup_state():

    keys = [
        "signup_otp_sent_email",
        "signup_verified_email",
        "signup_pending_name",
        "signup_pending_mobile",
        "signup_pending_role",
        "signup_pending_password",
        "signup_account_created",
    ]

    for key in keys:

        if key in st.session_state:
            del st.session_state[key]


# =========================================================
# SIGNUP PAGE
# =========================================================

def render_signup():

    initialize_signup_state()

    # -----------------------------------------------------
    # CSS DESIGN
    # -----------------------------------------------------

    st.markdown(
        """
        <style>

        .stApp {
            background:
                radial-gradient(
                    circle at 10% 10%,
                    rgba(0,190,155,.13),
                    transparent 35%
                ),
                radial-gradient(
                    circle at 90% 85%,
                    rgba(0,177,190,.10),
                    transparent 30%
                ),
                #041b24;
        }

        .signup-heading {
            text-align: center;
            color: #f2fffc;
            font-size: 34px;
            font-weight: 850;
            margin-top: 10px;
        }

        .signup-subtitle {
            text-align: center;
            color: #a9c9c6;
            font-size: 14px;
            margin-bottom: 22px;
        }

        .signup-eyebrow {
            text-align: center;
            color: #35e0bd;
            font-size: 10px;
            font-weight: 800;
            letter-spacing: 2px;
            margin-bottom: 8px;
        }

        div[data-testid="stTextInput"] label,
        div[data-testid="stSelectbox"] label {
            color: #e5f6f2 !important;
            font-weight: 650 !important;
        }

        div[data-testid="stTextInput"] input {
            color: #f3fffc !important;
            background: #0b3035 !important;
            border: 1px solid #477d76 !important;
            border-radius: 10px !important;
            min-height: 44px !important;
        }

        div[data-testid="stTextInput"] input::placeholder {
            color: #a5bfba !important;
        }

        div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
            color: #f3fffc !important;
            background: #0b3035 !important;
            border: 1px solid #477d76 !important;
            border-radius: 10px !important;
        }

        div[data-testid="stFormSubmitButton"] button,
        div[data-testid="stButton"] button {

            min-height: 44px !important;
            border-radius: 10px !important;

            background: linear-gradient(
                100deg,
                #087e6d,
                #079d91
            ) !important;

            border: 1px solid #29dabb !important;
            color: #ffffff !important;
            font-weight: 750 !important;
        }

        div[data-testid="stFormSubmitButton"] button p,
        div[data-testid="stButton"] button p {
            color: #ffffff !important;
            font-weight: 750 !important;
        }

        div[data-testid="stButton"] button:hover,
        div[data-testid="stFormSubmitButton"] button:hover {
            filter: brightness(1.15);
            box-shadow: 0 5px 20px rgba(0,210,170,.20);
        }

        .signup-note {
            text-align: center;
            color: #86aaa5;
            font-size: 11px;
            margin-top: 18px;
        }

        .signup-step {
            color: #39dfbd;
            font-size: 11px;
            font-weight: 800;
            letter-spacing: 1.5px;
            margin-top: 20px;
        }

        </style>
        """,
        unsafe_allow_html=True,
    )

    # -----------------------------------------------------
    # CENTER LAYOUT
    # -----------------------------------------------------

    left, center, right = st.columns([1, 2.2, 1])

    with center:

        st.markdown(
            """
            <div class="signup-eyebrow">
                CREATE YOUR SAFE ACCOUNT
            </div>

            <div class="signup-heading">
                Create Your Account
            </div>

            <div class="signup-subtitle">
                Join SafeSense AI and stay informed about product safety.
            </div>
            """,
            unsafe_allow_html=True,
        )

        # -------------------------------------------------
        # BACK TO LOGIN
        # -------------------------------------------------

        if st.button(
            "← Back to Login",
            key="signup_back",
            use_container_width=True,
        ):

            clear_signup_state()
            st.session_state.ss_page = "login"
            st.rerun()

        # -------------------------------------------------
        # ACCOUNT DETAILS
        # -------------------------------------------------

        with st.form("safesense_signup_form"):

            full_name = st.text_input(
                "Full Name",
                placeholder="Enter your full name",
                key="signup_full_name",
            )

            email = st.text_input(
                "Email Address",
                placeholder="Enter your email address",
                key="signup_email",
            )

            mobile = st.text_input(
                "Mobile Number",
                placeholder="10-digit mobile number",
                key="signup_mobile",
            )

            role_label = st.selectbox(
                "Select Account Type",
                [
                    "General User",
                    "Restaurant Owner",
                ],
                key="signup_role",
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Create password (minimum 8 characters)",
                key="signup_password",
            )

            confirm_password = st.text_input(
                "Confirm Password",
                type="password",
                placeholder="Re-enter your password",
                key="signup_confirm_password",
            )

            send_otp = st.form_submit_button(
                "Send Email OTP →",
                use_container_width=True,
            )

        # -------------------------------------------------
        # SEND OTP
        # -------------------------------------------------

        if send_otp:

            clean_name = full_name.strip()
            clean_email = email.strip().lower()
            clean_mobile = mobile.strip()

            if not clean_name:

                st.error("Please enter your full name.")

            elif not re.fullmatch(
                r"[^@\s]+@[^@\s]+\.[^@\s]+",
                clean_email
            ):

                st.error("Please enter a valid email address.")

            elif not re.fullmatch(
                r"[6-9][0-9]{9}",
                clean_mobile
            ):

                st.error("Enter a valid 10-digit Indian mobile number.")

            elif len(password) < 8:

                st.error("Password must contain at least 8 characters.")

            elif password != confirm_password:

                st.error("Passwords do not match.")

            else:

                role = (
                    "general_user"
                    if role_label == "General User"
                    else "restaurant_owner"
                )

                # Save details BEFORE API call.
                # This allows OTP verification even during cooldown.

                st.session_state.signup_otp_sent_email = clean_email
                st.session_state.signup_verified_email = ""
                st.session_state.signup_pending_name = clean_name
                st.session_state.signup_pending_mobile = clean_mobile
                st.session_state.signup_pending_role = role
                st.session_state.signup_pending_password = password

                with st.spinner("Sending email verification OTP..."):

                    ok, result = api_post(
                        "send-otp",
                        {"email": clean_email},
                    )

                if ok:

                    st.success(
                        "OTP sent successfully! Please check your email."
                    )

                else:

                    error_message = str(result)

                    if (
                        "wait" in error_message.lower()
                        or "another otp" in error_message.lower()
                        or "cooldown" in error_message.lower()
                    ):

                        st.warning(
                            "An OTP was recently requested. "
                            "If you already received it, enter that OTP below. "
                            "Otherwise wait until the cooldown ends."
                        )

                    else:

                        st.error(error_message)

                # Refresh to display OTP input section.
                st.rerun()

        # -------------------------------------------------
        # OTP VERIFICATION
        # -------------------------------------------------

        otp_email = st.session_state.signup_otp_sent_email

        if otp_email and not st.session_state.signup_verified_email:

            st.markdown("---")

            st.markdown(
                '<div class="signup-step">'
                'STEP 2 · EMAIL VERIFICATION'
                '</div>',
                unsafe_allow_html=True,
            )

            st.subheader("Verify Your Email")

            st.caption(
                f"Verification code sent to: {otp_email}"
            )

            with st.form("verify_email_otp_form"):

                otp = st.text_input(
                    "Enter 6-digit OTP",
                    max_chars=6,
                    placeholder="Enter OTP received in your email",
                    key="signup_otp_input",
                )

                verify_clicked = st.form_submit_button(
                    "Verify Email OTP →",
                    use_container_width=True,
                )

            if verify_clicked:

                clean_otp = otp.strip()

                if not re.fullmatch(r"[0-9]{6}", clean_otp):

                    st.error("Please enter a valid 6-digit OTP.")

                else:

                    with st.spinner("Verifying your email..."):

                        ok, result = api_post(
                            "verify-otp",
                            {
                                "email": otp_email,
                                "otp": clean_otp,
                            },
                        )

                    if ok:

                        st.session_state.signup_verified_email = otp_email

                        st.success(
                            "Email OTP verified successfully!"
                        )

                        st.rerun()

                    else:

                        st.error(result)

        # -------------------------------------------------
        # CREATE ACCOUNT
        # -------------------------------------------------

        verified_email = st.session_state.signup_verified_email

        if verified_email and not st.session_state.signup_account_created:

            st.markdown("---")

            st.markdown(
                '<div class="signup-step">'
                'STEP 3 · ACCOUNT CREATION'
                '</div>',
                unsafe_allow_html=True,
            )

            st.success(
                f"Email verified successfully: {verified_email}"
            )

            st.info(
                "Your details are ready. Click below to create your account."
            )

            if st.button(
                "Create Account →",
                key="signup_create_account",
                type="primary",
                use_container_width=True,
            ):

                payload = {
                    "email": verified_email,
                    "password": st.session_state.signup_pending_password,
                    "full_name": st.session_state.signup_pending_name,
                    "mobile_number": st.session_state.signup_pending_mobile,
                    "role": st.session_state.signup_pending_role,
                }

                with st.spinner("Creating your SafeSense AI account..."):

                    ok, result = api_post(
                        "register",
                        payload,
                    )

                if ok and result.get("success"):

                    st.session_state.signup_account_created = True

                    # Clear password after successful registration.
                    st.session_state.signup_pending_password = ""

                    st.success("Account created successfully!")

                    st.balloons()

                    st.rerun()

                else:

                    st.error(
                        result.get("detail")
                        or result.get("message")
                        or "Account creation failed."
                    )

        # -------------------------------------------------
        # SUCCESS
        # -------------------------------------------------

        if st.session_state.signup_account_created:

            st.success(
                "Your SafeSense AI account is ready!"
            )

            if st.button(
                "Go to Login →",
                key="signup_go_login",
                type="primary",
                use_container_width=True,
            ):

                clear_signup_state()

                st.session_state.ss_page = "login"

                st.rerun()

        # -------------------------------------------------
        # FOOTER
        # -------------------------------------------------

        st.markdown(
            """
            <div class="signup-note">
                Secure email verification powered by SafeSense AI
            </div>
            """,
            unsafe_allow_html=True,
        )
