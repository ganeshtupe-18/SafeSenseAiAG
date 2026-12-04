
import secrets
import hashlib
import time
from threading import Lock

OTP_LENGTH = 6
OTP_EXPIRY_SECONDS = 300
OTP_RESEND_COOLDOWN = 60
MAX_OTP_ATTEMPTS = 5

_otp_store = {}
_otp_lock = Lock()


def _normalise_email(email):
    return email.strip().lower()


def _storage_key(email, purpose):
    return (_normalise_email(email), purpose)


def generate_otp():
    return f"{secrets.randbelow(900000) + 100000}"


def hash_otp(otp):
    return hashlib.sha256(otp.encode()).hexdigest()


def send_otp_for_purpose(email, purpose):
    email = _normalise_email(email)

    if not email:
        raise ValueError("Email address is required.")

    if purpose not in {"signup", "password_reset"}:
        raise ValueError("Invalid OTP purpose.")

    current_time = time.time()
    key = _storage_key(email, purpose)

    with _otp_lock:
        existing = _otp_store.get(key)

        if existing:
            elapsed = current_time - existing["created_at"]

            if elapsed < OTP_RESEND_COOLDOWN:
                remaining = max(1, int(OTP_RESEND_COOLDOWN - elapsed))
                raise ValueError(
                    f"Please wait {remaining} seconds before requesting another OTP."
                )

        otp = generate_otp()

        _otp_store[key] = {
            "otp_hash": hash_otp(otp),
            "created_at": current_time,
            "expires_at": current_time + OTP_EXPIRY_SECONDS,
            "attempts": 0,
            "verified": False,
        }

    return otp


def verify_otp_for_purpose(email, entered_otp, purpose):
    email = _normalise_email(email)
    entered_otp = entered_otp.strip()
    key = _storage_key(email, purpose)

    with _otp_lock:
        record = _otp_store.get(key)

        if not record:
            return False, "No OTP found. Please request a new OTP."

        if time.time() > record["expires_at"]:
            _otp_store.pop(key, None)
            return False, "OTP expired. Please request a new OTP."

        if record["attempts"] >= MAX_OTP_ATTEMPTS:
            _otp_store.pop(key, None)
            return False, "Maximum OTP attempts exceeded."

        if not (len(entered_otp) == OTP_LENGTH and entered_otp.isdigit()):
            record["attempts"] += 1
            return False, "Please enter a valid 6-digit OTP."

        entered_hash = hash_otp(entered_otp)

        if not secrets.compare_digest(entered_hash, record["otp_hash"]):
            record["attempts"] += 1
            remaining = MAX_OTP_ATTEMPTS - record["attempts"]

            if remaining <= 0:
                _otp_store.pop(key, None)
                return False, "Maximum OTP attempts exceeded."

            return False, f"Incorrect OTP. {remaining} attempts remaining."

        record["verified"] = True
        return True, "Email OTP verified successfully."


def is_otp_verified(email, purpose):
    key = _storage_key(email, purpose)

    with _otp_lock:
        record = _otp_store.get(key)

        return bool(
            record
            and record.get("verified")
            and time.time() <= record["expires_at"]
        )


def clear_otp_for_purpose(email, purpose):
    key = _storage_key(email, purpose)

    with _otp_lock:
        _otp_store.pop(key, None)


# Existing Signup functions — unchanged API

def send_otp(email):
    return send_otp_for_purpose(email, "signup")


def verify_otp(email, entered_otp):
    return verify_otp_for_purpose(email, entered_otp, "signup")


def is_email_verified(email):
    return is_otp_verified(email, "signup")


def clear_otp(email):
    clear_otp_for_purpose(email, "signup")


# Password Reset functions

def send_password_reset_otp(email):
    return send_otp_for_purpose(email, "password_reset")


def verify_password_reset_otp(email, entered_otp):
    return verify_otp_for_purpose(email, entered_otp, "password_reset")


def is_password_reset_verified(email):
    return is_otp_verified(email, "password_reset")


def clear_password_reset_otp(email):
    clear_otp_for_purpose(email, "password_reset")
