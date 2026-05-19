from datetime import datetime
import os


def generate_report(email_data, score, risk, reasons):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    report_name = f"report_{timestamp}.html"
    report_path = os.path.join("../reports", report_name)

    html = f"""
    <html>
    <head>
        <title>Phishing Report</title>
        <style>
            body {{
                font-family: Arial;
                margin: 40px;
            }}

            .high {{
                color: red;
            }}

            .medium {{
                color: orange;
            }}

            .low {{
                color: green;
            }}
        </style>
    </head>

    <body>
        <h1>Phishing Analysis Report</h1>

        <h2>Email Information</h2>

        <p><strong>Sender:</strong> {email_data['sender']}</p>
        <p><strong>Subject:</strong> {email_data['subject']}</p>

        <h2>Risk Assessment</h2>

        <p>
            <strong>Risk Level:</strong>
            <span class="{risk.lower()}">{risk}</span>
        </p>

        <p><strong>Score:</strong> {score}</p>

        <h2>Detection Reasons</h2>

        <ul>
    """

    for reason in reasons:
        html += f"<li>{reason}</li>"

    html += """
        </ul>
    </body>
    </html>
    """

    with open(report_path, "w", encoding="utf-8") as file:
        file.write(html)

    return report_name