import os
import smtplib
from email.message import EmailMessage
from datetime import datetime
from celery_app import celery
from dotenv import load_dotenv

load_dotenv()

LOG_FILE = "app.log"

@celery.task
def send_email_task(recipient_email):
    msg = EmailMessage()
    msg["Subject"] = "Test Email"
    msg["From"] = os.getenv("FROM_EMAIL")
    msg["To"] = recipient_email
    msg.set_content("Hello! This is a Celery + RabbitMQ test email.")

    with smtplib.SMTP(os.getenv("SMTP_HOST"), int(os.getenv("SMTP_PORT"))) as server:
        server.starttls()
        server.login(os.getenv("SMTP_USER"), os.getenv("SMTP_PASSWORD"))
        server.send_message(msg)

    return f"Email sent to {recipient_email}"

def log_time_sync():
    now = datetime.now().isoformat()
    with open(LOG_FILE, "a") as f:
        f.write(now + "\n")
    return now

