import resend
import os
from dotenv import load_dotenv

load_dotenv()

resend.api_key = os.getenv("RESEND_API_KEY")


def send_email_report(receiver_email, report_text, account_name):

    response = resend.Emails.send({
        "from": "Phishing Bot <onboarding@resend.dev>",
        "to": receiver_email,
        "subject": f"Phishing Report - {account_name}",
        "text": report_text
    })

    print("\n[OK] Email sent via BOT")
    return response