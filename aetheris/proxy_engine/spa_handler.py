"""Handle Single Page Applications (React, Angular) for proper redirection."""
import json
import logging
from aiohttp import web

logger = logging.getLogger(__name__)

class SPAHandler:
    def __init__(self):
        self.state_store = {}

    async def inject_spa_script(self, html: str) -> str:
        injection = """
        <script>
        (function() {
            var originalPushState = history.pushState;
            var originalReplaceState = history.replaceState;

            history.pushState = function(state, title, url) {
                originalPushState.call(this, state, title, url);
                window.dispatchEvent(new Event('popstate'));
            };
            history.replaceState = function(state, title, url) {
                originalReplaceState.call(this, state, title, url);
                window.dispatchEvent(new Event('popstate'));
            };

            window.addEventListener('popstate', function() {
                fetch('/__spa_route', {
                    method: 'POST',
                    body: JSON.stringify({url: window.location.pathname}),
                    headers: {'Content-Type': 'application/json'}
                });
            });
        })();
        </script>
        """
        return html.replace('</body>', injection + '</body>')
