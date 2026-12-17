import os

import resend

resend.api_key = os.environ["RESEND_API_KEY"]
FROM = os.environ.get("EMAIL_FROM", "orders@larkfield.test")


def send_shipped(to: str, tracking_url: str, receipt_url: str) -> None:
    resend.Emails.send(
        {
            "from": FROM,
            "to": [to],
            "subject": "Your coffee is on its way",
            "html": f'<p>Track it <a href="{tracking_url}">here</a>. Your receipt is <a href="{receipt_url}">here</a>.</p>',
        }
    )
