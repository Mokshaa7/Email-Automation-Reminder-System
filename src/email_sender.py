import smtplib
from email.message import EmailMessage
from src.config import *

def send_email(receiver, subject, body):

    if DRY_RUN:
        print(f"[DRY RUN] Email to {receiver}")
        return "DRY_RUN"

    try:
        msg = EmailMessage()
        msg["Subject"] = subject
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = receiver
        msg.set_content(body)

        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(msg)

        return "SUCCESS"

    except Exception as e:
        return f"FAILED: {e}"