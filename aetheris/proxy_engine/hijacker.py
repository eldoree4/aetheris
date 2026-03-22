"""Session hijacking utilities."""
import json
import logging

logger = logging.getLogger(__name__)

class SessionHijacker:
    def __init__(self):
        self.captured_cookies = []
        self.captured_forms = []

    def capture_cookie(self, cookie: str):
        self.captured_cookies.append(cookie)
        logger.info("Captured cookie: %s", cookie)

    def store_captured_data(self, data):
        self.captured_forms.append(data)
        logger.info("Captured form data: %s", data)

    def export(self, path: str):
        with open(path, 'w') as f:
            json.dump({
                'cookies': self.captured_cookies,
                'forms': self.captured_forms
            }, f, indent=2)
