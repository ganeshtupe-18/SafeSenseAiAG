
"""Firestore initialization using Firebase Admin SDK.

Keep service-account credentials outside Git.
"""

import os
from pathlib import Path

import firebase_admin
from firebase_admin import credentials, firestore


def get_firebase_app():
    """Return an initialized Firebase Admin app."""

    project_id = os.getenv("FIREBASE_PROJECT_ID", "").strip()
    credentials_path = os.getenv("FIREBASE_CREDENTIALS_PATH", "").strip()

    if not project_id:
        raise RuntimeError(
            "FIREBASE_PROJECT_ID is missing from the .env configuration."
        )

    if not credentials_path:
        raise RuntimeError(
            "FIREBASE_CREDENTIALS_PATH is missing. "
            "Configure your Firebase service-account JSON path in .env."
        )

    path = Path(credentials_path).expanduser()

    if not path.is_absolute():
        project_root = Path(__file__).resolve().parents[2]
        path = project_root / path

    if not path.is_file():
        raise FileNotFoundError(
            f"Firebase service-account file not found: {path}"
        )

    try:
        app = firebase_admin.get_app()
    except ValueError:
        certificate = credentials.Certificate(str(path))
        app = firebase_admin.initialize_app(
            certificate,
            options={"projectId": project_id},
        )

    if app.project_id != project_id:
        raise RuntimeError(
            "Firebase project ID mismatch between the .env and "
            "initialized Firebase Admin app."
        )

    return app


def get_firestore_client():
    """Return an initialized Firestore client."""

    app = get_firebase_app()
    return firestore.client(app=app)
