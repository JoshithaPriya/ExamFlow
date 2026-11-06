"""Provides email delivery functionality for ExamFlow background tasks."""

import os
import smtplib
from email.message import EmailMessage


def send_email(recipient, subject, body, html=False):
    """Sends an email using the configured SMTP server."""

    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = os.environ["MAIL_USERNAME"]
    message["To"] = recipient

    if html:
        message.set_content(
            "Please view this email in an HTML-compatible email client."
        )
        message.add_alternative(body, subtype="html")
    else:
        message.set_content(body)

    with smtplib.SMTP(
        os.environ["MAIL_SERVER"], int(os.environ.get("MAIL_PORT", 587))
    ) as server:
        server.starttls()
        server.login(os.environ["MAIL_USERNAME"], os.environ["MAIL_PASSWORD"])
        server.send_message(message)


def send_email_with_attachment(recipient, subject, body, file_path):
    """Sends an email with a file attachment."""

    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = os.environ["MAIL_USERNAME"]
    message["To"] = recipient
    message.set_content(body)

    with open(file_path, "rb") as file:
        message.add_attachment(
            file.read(),
            maintype="text",
            subtype="csv",
            filename=os.path.basename(file_path),
        )

    with smtplib.SMTP(
        os.environ["MAIL_SERVER"], int(os.environ.get("MAIL_PORT", 587))
    ) as server:
        server.starttls()
        server.login(os.environ["MAIL_USERNAME"], os.environ["MAIL_PASSWORD"])
        server.send_message(message)
