from gmail_reader import get_latest_emails
from account_manager import list_accounts, add_account
from ai_detector import predict_phishing
from pdf_report import generate_pdf_report
from email_report import send_email_report


def build_report_text(name, results):

    report_text = f"""
PHISHING ANALYSIS REPORT
Account: {name}

========================
"""

    for email in results:
        report_text += f"""
FROM: {email['sender']}
SUBJECT: {email['subject']}
SCORE: {email['score']}/100
RISK: {email['risk']}
REASONS: {', '.join(email['reasons'])}

------------------------
"""

    return report_text


def menu():

    while True:

        print("\n======================")
        print("     PHISHING HUB")
        print("======================")
        print("1. List accounts")
        print("2. Add new account")
        print("3. Analyze account")
        print("4. Quit")

        choice = input("\nChoose: ")

        # ======================
        # LIST ACCOUNTS
        # ======================
        if choice == "1":

            accounts = list_accounts()

            print("\nSaved accounts:")

            if not accounts:
                print("No accounts found")

            for a in accounts:
                print("-", a)

        # ======================
        # ADD ACCOUNT
        # ======================
        elif choice == "2":

            name = input("\nAccount name: ")

            add_account(
                name,
                lambda x: get_latest_emails(x, 1)
            )

            print("\n[OK] Account added")

        # ======================
        # ANALYZE ACCOUNT
        # ======================
        elif choice == "3":

            name = input("\nAccount to analyze: ")

            emails = get_latest_emails(name, 5)

            results = []

            print("\n==============================")
            print(f"ANALYZING: {name}")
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
                    "reasons": [f"AI classified as {ai_risk}"]
                })

            # ======================
            # BUILD REPORT
            # ======================
            report_text = build_report_text(name, results)

            # ======================
            # EXPORT OPTIONS
            # ======================
            print("\n======================")
            print("EXPORT OPTIONS")
            print("======================")
            print("1. Generate PDF")
            print("2. Send report by email")

            export_choice = input("\nChoose: ")

            # ======================
            # PDF
            # ======================
            if export_choice == "1":

                pdf_path = generate_pdf_report(results, name)

                print("\nPDF GENERATED:")
                print(pdf_path)

            # ======================
            # EMAIL BOT
            # ======================
            elif export_choice == "2":

                receiver = input("\nReceiver email: ")

                send_email_report(receiver, report_text, name)

        # ======================
        # QUIT
        # ======================
        elif choice == "4":

            print("\nGoodbye!")
            break

        else:
            print("\nInvalid choice")


if __name__ == "__main__":
    menu()