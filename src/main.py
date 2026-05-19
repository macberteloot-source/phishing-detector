from gmail_reader import get_latest_emails
from ai_detector import predict_phishing
from pdf_report import generate_pdf_report


def analyze_account(account_name):

    emails = get_latest_emails(account_name, 5)

    results = []

    print("\n==============================")
    print(f"ANALYZING ACCOUNT: {account_name}")
    print("==============================")

    for email in emails:


        text = f"""
        Subject: {email['subject']}
        Sender: {email['sender']}
        Content: {email['content']}
        """


        ai_score, ai_risk = predict_phishing(text)

        print("\n--------------------------------")
        print("FROM:", email["sender"])
        print("SUBJECT:", email["subject"])
        print("CONTENT:", email["content"][:200])

        print("\nAI SCORE:", f"{ai_score}/100")
        print("AI RISK:", ai_risk)

        results.append({
            "sender": email["sender"],
            "subject": email["subject"],
            "score": ai_score,
            "risk": ai_risk,
            "reasons": [
                f"AI classified this email as {ai_risk}"
            ]
        })

    # GÉNÉRATION PDF
    pdf_path = generate_pdf_report(results, account_name)

    print("\n==============================")
    print("PDF GENERATED:")
    print(pdf_path)
    print("==============================")


if __name__ == "__main__":

    print("This file is now used by hub.py")
    print("Launch the project with:")
    print("python hub.py")