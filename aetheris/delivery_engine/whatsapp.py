"""Send WhatsApp messages via Business API."""
import requests
import logging

logger = logging.getLogger(__name__)

class WhatsAppSender:
    def __init__(self, phone_number_id: str = None, access_token: str = None):
        self.phone_number_id = phone_number_id
        self.access_token = access_token
        self.url = f"https://graph.facebook.com/v18.0/{phone_number_id}/messages" if phone_number_id else None
        self.headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json"
        } if access_token else None

    def send(self, to: str, message: str):
        if not self.url or not self.headers:
            logger.warning("WhatsApp not configured. Message not sent.")
            return
        payload = {
            "messaging_product": "whatsapp",
            "recipient_type": "individual",
            "to": to,
            "type": "text",
            "text": {"preview_url": True, "body": message}
        }
        try:
            response = requests.post(self.url, json=payload, headers=self.headers)
            response.raise_for_status()
            logger.info("WhatsApp message sent to %s", to)
        except Exception as e:
            logger.error("WhatsApp send failed: %s", e)
