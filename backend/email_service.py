
import os
import json
import urllib.request
import urllib.error


def send_contact_email(name, email, phone, subject, message):

    api_key = os.getenv("RESEND_API_KEY", "").strip()
    receiver = os.getenv("EMAIL_RECEIVER", "").strip()

    if not api_key:
        raise ValueError("RESEND_API_KEY is missing")

    if not receiver:
        raise ValueError("EMAIL_RECEIVER is missing")

    email_data = {
        "from": "Contact Form Website <onboarding@resend.dev>",
        "to": [receiver],
        "subject": f"New Contact Form Message: {subject}",
        "text": f"""
New contact form submission!

Name: {name}
Email: {email}
Phone: {phone}
Subject: {subject}

Message:
{message}
"""
    }

    payload = json.dumps(email_data).encode("utf-8")

    request = urllib.request.Request(
        "https://api.resend.com/emails",
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "Contact-Form-Website/1.0"
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            result = json.loads(response.read().decode("utf-8"))
            print("Resend email sent successfully!")
            print("Email ID:", result.get("id"))
            return True

    except urllib.error.HTTPError as error:
        error_details = error.read().decode("utf-8")
        print("RESEND ERROR:", error_details)
        raise RuntimeError("Resend email sending failed") from error
