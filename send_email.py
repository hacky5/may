import os
import resend

# Credentials are loaded from Vercel's environment variables
RESEND_API_KEY = os.getenv("RESEND_API_KEY")

resend.api_key = RESEND_API_KEY

def send_email_message(recipient_email, subject, html_body):
    """Sends an email using Resend."""
    if not RESEND_API_KEY:
        print("Resend API key is not configured.")
        return False

    try:
        params = {
            "from": "onboarding@resend.dev",
            "to": [recipient_email],
            "subject": subject,
            "html": html_body,
        }
        email = resend.Emails.send(params)
        print(f"Email sent to {recipient_email}: {email["id"]}")
        return True
    except Exception as e:
        print(f"Error sending email to {recipient_email}: {e}")
        return False