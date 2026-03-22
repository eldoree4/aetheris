"""Detect mobile user-agents and adapt pages."""
import random
import logging

logger = logging.getLogger(__name__)

class MobileEmulator:
    MOBILE_UA_LIST = [
        "Mozilla/5.0 (iPhone; CPU iPhone OS 15_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.0 Mobile/15E148 Safari/604.1",
        "Mozilla/5.0 (Linux; Android 11; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/94.0.4606.61 Mobile Safari/537.36",
        "Mozilla/5.0 (iPad; CPU OS 15_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.0 Mobile/15E148 Safari/604.1"
    ]

    def __init__(self):
        pass

    def is_mobile_request(self, user_agent: str) -> bool:
        mobile_keywords = ['Mobile', 'Android', 'iPhone', 'iPad', 'iPod', 'BlackBerry', 'Windows Phone']
        return any(k in user_agent for k in mobile_keywords)

    def get_mobile_user_agent(self) -> str:
        return random.choice(self.MOBILE_UA_LIST)

    async def adapt_for_mobile(self, html: str) -> str:
        if '<meta name="viewport"' not in html:
            viewport_meta = '<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">'
            html = html.replace('<head>', '<head>' + viewport_meta)
        return html
