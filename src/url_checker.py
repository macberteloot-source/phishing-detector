import re
from urllib.parse import urlparse
import validators

SUSPICIOUS_WORDS = [
    "login",
    "verify",
    "secure",
    "account",
    "banking",
    "update",
    "paypal",
    "password"
]

SUSPICIOUS_TLDS = [
    ".xyz",
    ".top",
    ".ru",
    ".tk"
]


def extract_urls(text):
    url_regex = r'https?://[^\s]+'
    return re.findall(url_regex, text)


def is_ip_address(domain):
    """
    Detect if domain is an IPv4 address
    """
    ip_pattern = r"^\d{1,3}(\.\d{1,3}){3}$"
    return re.match(ip_pattern, domain) is not None


def analyze_url(url):
    score = 0
    reasons = []

    # URL validation
    if not validators.url(url):
        score += 25
        reasons.append("Invalid URL format")

    parsed = urlparse(url)
    domain = parsed.netloc.lower()

    # 🔥 NEW: IP address detection
    if is_ip_address(domain):
        score += 30
        reasons.append("URL uses IP address instead of domain name")

    # Suspicious keywords in domain
    for word in SUSPICIOUS_WORDS:
        if word in domain:
            score += 10
            reasons.append(f"Suspicious keyword in URL: {word}")

    # Suspicious TLD detection
    for tld in SUSPICIOUS_TLDS:
        if domain.endswith(tld):
            score += 15
            reasons.append(f"Suspicious TLD detected: {tld}")

    # Too many hyphens
    if domain.count("-") >= 2:
        score += 10
        reasons.append("Too many hyphens in domain")

    # Extra safety checks
    if "localhost" in domain or "127.0.0.1" in domain:
        score += 25
        reasons.append("Localhost or loopback address detected")

    return score, reasons