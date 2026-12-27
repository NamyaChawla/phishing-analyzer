import csv
import re
from email import policy
from email.parser import BytesParser
from email.utils import parseaddr
from pathlib import Path
from urllib.parse import urlparse

FOLDER = Path("emails")
LIMIT = 200
WORDS = ["urgent", "verify", "password", "suspended", "immediately", "lottery"]


def get_domain(header):
    address = parseaddr(str(header or ""))[1]
    return address.split("@")[-1].lower() if "@" in address else ""


def get_body(message):
    part = message.get_body(preferencelist=("plain", "html"))
    return part.get_content() if part else ""


def analyze(path):
    with open(path, "rb") as file:
        message = BytesParser(policy=policy.default).parse(file)

    sender = get_domain(message["From"])
    reply_to = get_domain(message["Reply-To"])
    body = get_body(message)
    text = (str(message["Subject"] or "") + " " + body).lower()

    score = 0
    reasons = []

    found = [word for word in WORDS if word in text]
    if found:
        score += min(len(found), 3)
        reasons.append("words: " + " ".join(found))

    if reply_to and reply_to != sender:
        score += 3
        reasons.append("reply-to differs")

    ip_link = other_domain = plain_http = False
    for link in re.findall(r"https?://[^\s<>\"']+", body):
        try:
            host = urlparse(link).hostname or ""
        except ValueError:
            continue
        if re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", host):
            ip_link = True
        elif host != sender and not host.endswith("." + sender):
            other_domain = True
        if link.startswith("http://"):
            plain_http = True

    if ip_link:
        score += 3
        reasons.append("raw IP link")
    if other_domain:
        score += 2
        reasons.append("link to another domain")
    if plain_http:
        score += 1
        reasons.append("http link")

    if score >= 6:
        verdict = "HIGH"
    elif score >= 3:
        verdict = "MEDIUM"
    else:
        verdict = "LOW"
    return verdict, score, reasons


counts = {"HIGH": 0, "MEDIUM": 0, "LOW": 0}
errors = 0

with open("results.csv", "w", newline="", encoding="utf-8") as out:
    writer = csv.writer(out)
    writer.writerow(["file", "verdict", "score", "reasons"])

    for path in sorted(FOLDER.glob("*.eml"))[:LIMIT]:
        try:
            verdict, score, reasons = analyze(path)
        except Exception as problem:  # real emails are often malformed
            errors += 1
            writer.writerow([path.name, "ERROR", "", type(problem).__name__])
            continue
        counts[verdict] += 1
        writer.writerow([path.name, verdict, score, "; ".join(reasons)])

print("Results:", counts)
print("Could not read:", errors)
print("Details saved to results.csv")