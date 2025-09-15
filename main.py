from imapclient import IMAPClient
import pyzmail
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

EMAIL = os.getenv("EMAIL")
APP_PASSWORD = os.getenv("APP_PASSWORD")
SENDER = os.getenv("SENDER")

with IMAPClient("imap.gmail.com") as server:
    server.login(EMAIL, APP_PASSWORD)
    server.select_folder("INBOX")
    messages = server.search(["FROM", SENDER])
    for i, uid in enumerate(messages, 1):
        raw = server.fetch([uid], ["RFC822"])[uid][b"RFC822"]
        mail = pyzmail.PyzMessage.factory(raw)
        subject = mail.get_subject()
        body = ""
        if mail.text_part:
            body = mail.text_part.get_payload().decode(mail.text_part.charset)
        elif mail.html_part:
            body = mail.html_part.get_payload().decode(mail.html_part.charset)
        with open(f"email_{i}.txt", "w", encoding="utf-8") as f:
            f.write(f"Subject: {subject}\n\n{body}")
    print(f"Downloaded {len(messages)} emails from {SENDER}")
