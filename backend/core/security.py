"""Security helpers for Firebase ID-token verification."""

from functools import wraps

from firebase_admin import auth
from firebase_admin import exceptions as firebase_exceptions

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer


bearer_scheme = HTTPBearer(auto_error=False)


def verify_firebase_token(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
):
    """Verify Firebase ID token and return authenticated user claims."""

    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication token is missing.",
        )

    if credentials.scheme.lower() != "bearer":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication scheme.",
        )

    try:
        decoded_token = auth.verify_id_token(credentials.credentials)
        return decoded_token

    except (ValueError, firebase_exceptions.FirebaseError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired Firebase authentication token.",
        )


def get_current_user(
    decoded_token: dict = Depends(verify_firebase_token),
):
    """Return authenticated user's verified identity."""

    return {
        "uid": decoded_token.get("uid"),
        "phone_number": decoded_token.get("phone_number"),
        "email": decoded_token.get("email"),
    }