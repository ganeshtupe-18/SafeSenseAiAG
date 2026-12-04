import os
import smtplib

from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()


SMTP_EMAIL = os.getenv("SMTP_EMAIL")
SMTP_APP_PASSWORD = os.getenv("SMTP_APP_PASSWORD")
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))


def send_email(to_email, subject, body):

    if not SMTP_EMAIL or not SMTP_APP_PASSWORD:
        raise ValueError("SMTP credentials are missing in .env")

    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = SMTP_EMAIL
    message["To"] = to_email
    message.set_content(body)

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:

            server.starttls()

            server.login(
                SMTP_EMAIL,
                SMTP_APP_PASSWORD
            )

            server.send_message(message)

        return True

    except Exception as error:
        print("Email sending failed:", error)
        raise


def send_test_email(to_email):

    subject = "SafeSense AI - Email Configuration Test"

    body = """
Hello!

Your Gmail SMTP configuration is working successfully.

SafeSense AI Email Service is ready.

Regards,
SafeSense AI Team
"""

    return send_email(
        to_email,
        subject,
        body
    )