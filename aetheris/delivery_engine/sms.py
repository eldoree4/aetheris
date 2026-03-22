"""Send SMS via Twilio."""
import logging

logger = logging.getLogger(__name__)

class SMSSender:
    def __init__(self, account_sid: str = None, auth_token: str = None, from_number: str = None):
        self.account_sid = account_sid
        self.auth_token = auth_token
        self.from_number = from_number
        self.client = None
        if account_sid and auth_token:
            try:
                from twilio.rest import Client
                self.client = Client(account_sid, auth_token)
            except ImportError:
                logger.warning("Twilio not installed. SMS sending disabled.")

    def send(self, to: str, message: str):
        if not self.client:
            logger.warning("Twilio client not initialized. SMS not sent.")
            return
        try:
            self.client.messages.create(
                body=message,
                from_=self.from_number,
                to=to
            )
            logger.info("SMS sent to %s", to)
        except Exception as e:
            logger.error("SMS send failed: %s", e)
