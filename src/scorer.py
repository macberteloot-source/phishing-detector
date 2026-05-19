def calculate_risk(score):
    if score < 20:
        return "C'est SAFE !"
    elif score < 50:
        return "Oula Douteux"
    else:
        return "C'est un mail de phishing"