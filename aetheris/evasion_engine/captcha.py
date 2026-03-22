"""CAPTCHA solver via 2Captcha."""
import requests
import time
import logging

logger = logging.getLogger(__name__)

class CaptchaSolver:
    def __init__(self, api_key: str, service: str = "2captcha"):
        self.api_key = api_key
        self.service = service

    def solve_recaptcha_v2(self, site_key: str, page_url: str) -> str:
        if self.service == "2captcha":
            resp = requests.post("http://2captcha.com/in.php", data={
                "key": self.api_key,
                "method": "userrecaptcha",
                "googlekey": site_key,
                "pageurl": page_url,
                "json": 1
            })
            data = resp.json()
            if data['status'] != 1:
                raise Exception(f"2Captcha error: {data['request']}")
            request_id = data['request']
            for _ in range(30):
                time.sleep(5)
                result = requests.get(
                    f"http://2captcha.com/res.php?key={self.api_key}&action=get&id={request_id}&json=1"
                ).json()
                if result['status'] == 1:
                    return result['request']
                if result['request'] == 'CAPCHA_NOT_READY':
                    continue
                raise Exception(f"2Captcha error: {result['request']}")
            raise TimeoutError("CAPTCHA solving timeout")
