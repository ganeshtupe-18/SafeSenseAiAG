
"""Authentication endpoints for SafeSense AI."""

from typing import Literal

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr, Field

from firebase_admin import auth as firebase_auth
from backend.database.firestore import get_firebase_app

from backend.services.email_service import send_email
from backend.services.otp_service import (
    send_otp,
    verify_otp,
    clear_otp,
    send_password_reset_otp,
    verify_password_reset_otp,
    clear_password_reset_otp,
)
from backend.services.auth_service import (
    register_user,
    reset_user_password,
)


router = APIRouter(prefix="/auth", tags=["Authentication"])


# Request schemas

class SendOTPRequest(BaseModel):
    email: EmailStr


class VerifyOTPRequest(BaseModel):
    email: EmailStr
    otp: str = Field(min_length=6, max_length=6)


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)
    full_name: str = Field(min_length=3, max_length=100)
    mobile_number: str
    role: Literal["general_user", "restaurant_owner"]


class ResetPasswordRequest(BaseModel):
    email: EmailStr
    new_password: str = Field(min_length=8)
    confirm_password: str = Field(min_length=8)


# -----------------------------------------
# SIGNUP EMAIL OTP
# -----------------------------------------

@router.post("/send-otp")
def send_email_otp(request: SendOTPRequest):

    email = str(request.email).lower()

    try:
        otp = send_otp(email)

        send_email(
            to_email=email,
            subject="SafeSense AI - Email Verification OTP",
            body=f"""
Hello!

Your SafeSense AI verification OTP is:

{otp}

This OTP is valid for 5 minutes.

Please do not share this OTP with anyone.

Regards,
SafeSense AI Team
"""
        )

        return {
            "success": True,
            "message": "OTP sent successfully."
        }

    except ValueError as error:
        raise HTTPException(status_code=429, detail=str(error))

    except Exception as error:
        print("Signup OTP error:", error)
        clear_otp(email)
        raise HTTPException(
            status_code=500,
            detail="Unable to send OTP."
        )


@router.post("/verify-otp")
def verify_email_otp(request: VerifyOTPRequest):

    email = str(request.email).lower()

    success, message = verify_otp(email, request.otp)

    if not success:
        raise HTTPException(status_code=400, detail=message)

    return {
        "success": True,
        "message": message
    }


# -----------------------------------------
# REGISTER USER
# -----------------------------------------

@router.post("/register")
def register_new_user(request: RegisterRequest):

    try:
        result = register_user(
            email=str(request.email),
            password=request.password,
            full_name=request.full_name,
            mobile_number=request.mobile_number,
            role=request.role,
        )

        return result

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception as error:
        print("Registration error:", error)
        raise HTTPException(
            status_code=500,
            detail="Account registration failed."
        )


# -----------------------------------------
# FORGOT PASSWORD - SEND OTP
# -----------------------------------------

@router.post("/forgot-password/send-otp")
def send_reset_password_otp(request: SendOTPRequest):

    email = str(request.email).lower()

    try:
        # Check whether the Firebase account exists.
        try:
            app = get_firebase_app()
            firebase_auth.get_user_by_email(email, app=app)
        except firebase_auth.UserNotFoundError:
            # Generic response avoids revealing whether an account exists.
            return {
                "success": True,
                "message": "If an account exists, an OTP will be sent."
            }

        otp = send_password_reset_otp(email)

        send_email(
            to_email=email,
            subject="SafeSense AI - Password Reset OTP",
            body=f"""
Hello!

Your SafeSense AI password reset OTP is:

{otp}

This OTP is valid for 5 minutes.

Do not share this OTP with anyone.

If you did not request a password reset, please ignore this email.

Regards,
SafeSense AI Team
"""
        )

        return {
            "success": True,
            "message": "Password reset OTP sent successfully."
        }

    except ValueError as error:
        raise HTTPException(status_code=429, detail=str(error))

    except Exception as error:
        print("Password reset OTP error:", error)
        clear_password_reset_otp(email)
        raise HTTPException(
            status_code=500,
            detail="Unable to send password reset OTP."
        )


# -----------------------------------------
# FORGOT PASSWORD - VERIFY OTP
# -----------------------------------------

@router.post("/forgot-password/verify-otp")
def verify_reset_password_otp(request: VerifyOTPRequest):

    email = str(request.email).lower()

    success, message = verify_password_reset_otp(
        email,
        request.otp
    )

    if not success:
        raise HTTPException(
            status_code=400,
            detail=message
        )

    return {
        "success": True,
        "message": "Password reset OTP verified successfully."
    }


# -----------------------------------------
# FORGOT PASSWORD - RESET PASSWORD
# -----------------------------------------

@router.post("/forgot-password/reset")
def reset_password(request: ResetPasswordRequest):

    email = str(request.email).lower()

    if request.new_password != request.confirm_password:
        raise HTTPException(
            status_code=400,
            detail="Passwords do not match."
        )

    try:
        result = reset_user_password(
            email=email,
            new_password=request.new_password
        )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        print("Password reset error:", error)
        raise HTTPException(
            status_code=500,
            detail="Unable to reset password."
        )
