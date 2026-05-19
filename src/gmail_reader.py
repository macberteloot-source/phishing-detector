from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
import os
import pickle

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

TOKEN_DIR = "tokens"


def get_service(account_name="default"):
    os.makedirs(TOKEN_DIR, exist_ok=True)

    token_file = os.path.join(TOKEN_DIR, f"{account_name}.pickle")

    creds = None

    if os.path.exists(token_file):
        with open(token_file, "rb") as token:
            creds = pickle.load(token)

    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file(
            os.path.join(os.path.dirname(__file__), "..", "credentials.json"),
            SCOPES
        )

        creds = flow.run_local_server(port=0)

        with open(token_file, "wb") as token:
            pickle.dump(creds, token)

    return build("gmail", "v1", credentials=creds)


def get_latest_emails(account_name="default", max_results=5):
    service = get_service(account_name)

    results = service.users().messages().list(
        userId="me",
        maxResults=max_results
    ).execute()

    messages = results.get("messages", [])

    emails = []

    for msg in messages:
        msg_data = service.users().messages().get(
            userId="me",
            id=msg["id"],
            format="full"
        ).execute()

        headers = msg_data["payload"].get("headers", [])

        sender = ""
        subject = ""

        for h in headers:
            if h["name"] == "From":
                sender = h["value"]
            if h["name"] == "Subject":
                subject = h["value"]

        snippet = msg_data.get("snippet", "")

        emails.append({
            "sender": sender,
            "subject": subject,
            "content": snippet
        })

    return emails