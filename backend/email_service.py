
import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()

def send_contact_email(name, email, phone, subject, message):
    sender = os.getenv("EMAIL_SENDER", "").strip()
    password = os.getenv("EMAIL_PASSWORD", "").replace(" ", "")
    receiver = os.getenv("EMAIL_RECEIVER", "").strip()

    if not sender or not password or not receiver:
        raise ValueError("Gmail settings are missing in .env")

    msg = EmailMessage()
    msg["Subject"] = f"New Contact Form Message: {subject}"
    msg["From"] = sender
    msg["To"] = receiver

    msg.set_content(f"""
New contact form submission!

Name: {name}
Email: {email}
Phone: {phone}
Subject: {subject}

Message:
{message}
""")

    print("Connecting to Gmail SMTP using SSL port 465...")

    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465,
        timeout=30
    ) as server:

        print("SMTP connection established.")
        server.login(sender, password)
        print("Gmail authentication successful.")

        server.send_message(msg)
        print("Email sent successfully!")

    return True
