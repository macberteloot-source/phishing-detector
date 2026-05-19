PHISHING_KEYWORDS = [
    "urgent",
    "verify your account",
    "password expired",
    "click here",
    "suspended",
    "limited access",
    "confirm identity",
    "security alert",
    "login now",
    "update account"
]

PROMO_SPAM_KEYWORDS = [
    "remise",
    "promo",
    "offre",
    "50%",
    "-80%",
    "urgent",
    "dernière chance",
    "liquidation"
]


def keyword_analysis(text):
    score = 0
    reasons = []

    lower_text = text.lower()

    for keyword in PHISHING_KEYWORDS:
        if keyword in lower_text:
            score += 10
            reasons.append(f"Phishing keyword: {keyword}")

    return score, reasons


def sender_analysis(sender):
    score = 0
    reasons = []

    sender = sender.lower()

    if "gmail.com" in sender or "outlook.com" in sender or "yahoo.com" in sender:
        score += 10
        reasons.append("Sender uses public email provider")

    return score, reasons


def promo_analysis(text):
    score = 0
    reasons = []

    lower_text = text.lower()

    for word in PROMO_SPAM_KEYWORDS:
        if word in lower_text:
            score += 8
            reasons.append(f"Marketing/spam keyword: {word}")

    return score, reasons