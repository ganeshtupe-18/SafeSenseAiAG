
"""Authentication and user registration service."""

import re

from firebase_admin import auth
from backend.database.firestore import get_firestore_client
from backend.database.firestore import get_firestore_client, get_firebase_app

from backend.services.otp_service import (
    is_email_verified,
    clear_otp,
    is_password_reset_verified,
    clear_password_reset_otp,
)


ALLOWED_ROLES = {"general_user", "restaurant_owner"}


def register_user(
    email: str,
    password: str,
    full_name: str,
    mobile_number: str,
    role: str,
):
    """Create Firebase account and save user profile."""

    email = email.strip().lower()
    full_name = full_name.strip()
    mobile_number = mobile_number.strip()

    if not is_email_verified(email):
        raise ValueError("Please verify your email before registration.")

    if role not in ALLOWED_ROLES:
        raise ValueError("Invalid account role.")

    if len(full_name) < 3:
        raise ValueError("Please enter a valid full name.")

    if not re.fullmatch(r"[6-9]\d{9}", mobile_number):
        raise ValueError("Please enter a valid Indian mobile number.")

    if len(password) < 8:
        raise ValueError("Password must contain at least 8 characters.")

    db = get_firestore_client()
    user_record = None

    try:
        user_record = auth.create_user(
            email=email,
            password=password,
            display_name=full_name,
            email_verified=True,
        )

        uid = user_record.uid

        profile = {
            "uid": uid,
            "email": email,
            "display_name": full_name,
            "mobile_number": mobile_number,
            "role": role,
            "email_verified": True,
            "account_status": "active",
        }

        db.collection("users").document(uid).set(profile)

        clear_otp(email)

        return {
            "success": True,
            "message": "Account created successfully.",
            "uid": uid,
            "email": email,
            "role": role,
        }

    except Exception:
        if user_record is not None:
            try:
                auth.delete_user(user_record.uid)
            except Exception:
                pass

        raise



def reset_user_password(email: str, new_password: str):
    """Reset an existing Firebase user's password after email OTP verification."""

    email = email.strip().lower()

    if not email:
        raise ValueError("Email address is required.")

    if len(new_password) < 8:
        raise ValueError("Password must contain at least 8 characters.")

    if not is_password_reset_verified(email):
        raise ValueError("Please verify your password reset OTP first.")

    try:
        app = get_firebase_app()

        user_record = auth.get_user_by_email(
            email,
            app=app
        )

        auth.update_user(
            user_record.uid,
            password=new_password,
            app=app,
        )

        clear_password_reset_otp(email)

        return {
            "success": True,
            "message": "Password reset successfully. Please login again.",
        }

    except auth.UserNotFoundError:
        raise ValueError("No account found with this email address.")

