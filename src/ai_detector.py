import os
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

MODEL_FILE = "phishing_model.pkl"
VECT_FILE = "vectorizer.pkl"



TRAIN_DATA = [


("urgent your account has been suspended click here immediately", 1),
("verify your password or your account will be locked", 1),
("security alert unusual login detected confirm identity", 1),
("your bank account is blocked login to restore access", 1),
("we detected suspicious activity reset your password now", 1),
("confirm your identity immediately to avoid deletion", 1),
("paypal security alert login required immediately", 1),
("apple id locked verify your account", 1),
("microsoft account compromised reset password now", 1),
("your payment failed update billing information", 1),
("limited time offer click here now", 1),
("you won a prize claim it immediately", 1),
("your session expired login again", 1),
("unauthorized login attempt detected secure your account", 1),
("action required confirm your email address", 1),
("your account will be closed if no response", 1),
("billing error update your credit card", 1),
("click link to verify your account", 1),
("account suspended suspicious activity detected", 1),
("security breach reset password immediately", 1),


("your order has been shipped successfully", 0),
("meeting scheduled for tomorrow at 10am", 0),
("project update attached please review", 0),
("thank you for your application", 0),
("invoice for your recent purchase", 0),
("your subscription has been renewed", 0),
("welcome to our service onboarding details", 0),
("your flight booking is confirmed", 0),
("monthly report is available", 0),
("your password was changed by you", 0),
("team meeting agenda for friday", 0),
("here is the document you requested", 0),
("your delivery is on the way", 0),
("system update completed successfully", 0),
("please find attached report", 0),
("schedule for next sprint meeting", 0),
("your ticket has been resolved", 0),
("training session scheduled", 0),
("your access has been approved", 0),
("thank you for your message", 0),


  
    ("click link to avoid account suspension", 1),
    ("verify your identity immediately", 1),
    ("login to prevent account deletion", 1),
    ("secure your account now urgent action needed", 1),
    ("your account will be closed if you do not respond", 1),
    ("confirm your credit card details", 1),
    ("your session is expired login again", 1),
    ("new login detected was this you confirm", 1),
    ("payment declined update your information", 1),
    ("security breach detected reset password now", 1),

    
    ("let's schedule a call next week", 0),
    ("can you review the attached file", 0),
    ("thanks for your help yesterday", 0),
    ("please find the minutes of meeting", 0),
    ("we confirmed your registration", 0),
    ("your ticket has been resolved", 0),
    ("here is your receipt", 0),
    ("team update for sprint planning", 0),
    ("training session scheduled for friday", 0),
    ("your access has been approved", 0),
]


def train_model():
    texts = [t[0] for t in TRAIN_DATA]
    labels = [t[1] for t in TRAIN_DATA]

    vectorizer = TfidfVectorizer(stop_words="english")
    X = vectorizer.fit_transform(texts)

    model = LogisticRegression(max_iter=1000)
    model.fit(X, labels)

    joblib.dump(model, MODEL_FILE)
    joblib.dump(vectorizer, VECT_FILE)


def load_model():
    if not os.path.exists(MODEL_FILE):
        train_model()

    model = joblib.load(MODEL_FILE)
    vectorizer = joblib.load(VECT_FILE)

    return model, vectorizer


def predict_phishing(text):
    model, vectorizer = load_model()

    X = vectorizer.transform([text])
    proba = model.predict_proba(X)[0][1]

    score = int(proba * 100)

    if score < 30:
        risk = "SAFE"
    elif score < 70:
        risk = "SUSPICIOUS"
    else:
        risk = "PHISHING"

    return score, risk