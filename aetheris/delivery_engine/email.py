"""Send emails via SMTP."""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import logging

logger = logging.getLogger(__name__)

class EmailSender:
    def __init__(self, smtp_server: str = None, smtp_port: int = 25, username: str = None, password: str = None, from_email: str = None):
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.username = username
        self.password = password
        self.from_email = from_email

    def send(self, to: str, subject: str, body: str):
        if not self.smtp_server:
            logger.warning("SMTP not configured. Email not sent.")
            return
        msg = MIMEMultipart()
        msg['From'] = self.from_email or "test@example.com"
        msg['To'] = to
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'html'))
        try:
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                if self.username and self.password:
                    server.starttls()
                    server.login(self.username, self.password)
                server.send_message(msg)
            logger.info("Email sent to %s", to)
        except Exception as e:
            logger.error("Email send failed: %s", e)
