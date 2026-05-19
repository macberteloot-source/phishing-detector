from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from datetime import datetime
import os


def draw_header(c, width, y, account_name):
    c.setFillColor(colors.darkblue)
    c.rect(0, y - 40, width, 60, fill=1)

    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, "PHISHING ANALYSIS REPORT")

    c.setFont("Helvetica", 10)
    c.drawString(50, y - 15, f"Account: {account_name}")
    c.drawString(300, y - 15, f"Date: {datetime.now().strftime('%Y-%m-%d')}")


def risk_color(risk):
    if risk == "HIGH":
        return colors.red
    elif risk == "SUSPICIOUS":
        return colors.orange
    return colors.green


def generate_pdf_report(emails_data, account_name):
    filename = f"report_{account_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

    filepath = os.path.join("..", "reports", filename)
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    c = canvas.Canvas(filepath, pagesize=letter)
    width, height = letter

    y = height - 80

    draw_header(c, width, y, account_name)
    y -= 80

    for email in emails_data:

        if y < 150:
            c.showPage()
            y = height - 80
            draw_header(c, width, y, account_name)
            y -= 80

        # box background
        c.setFillColor(colors.whitesmoke)
        c.rect(40, y - 80, width - 80, 90, fill=1, stroke=0)

        # risk bar
        c.setFillColor(risk_color(email["risk"]))
        c.rect(40, y - 80, 5, 90, fill=1, stroke=0)

        # text
        c.setFillColor(colors.black)
        c.setFont("Helvetica-Bold", 11)
        c.drawString(55, y, f"From: {email['sender']}")

        c.setFont("Helvetica", 10)
        c.drawString(55, y - 15, f"Subject: {email['subject']}")

        # ✅ FIX ICI
        c.drawString(55, y - 30, f"Score: {email['score']}/100  |  Risk: {email['risk']}")

        reasons_text = ", ".join(email["reasons"][:2])
        c.setFont("Helvetica-Oblique", 9)
        c.drawString(55, y - 50, f"Reasons: {reasons_text}")

        y -= 110

    c.save()

    return filepath