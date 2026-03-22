"""Adapt phishing page content based on target profile."""
import asyncio
import logging
from typing import Dict, Any
from .models.local_llm import LocalLLM

logger = logging.getLogger(__name__)

class ContentAdapter:
    def __init__(self, use_llm: bool = True, llm_model: str = "mistralai/Mistral-7B-Instruct-v0.2"):
        self.use_llm = use_llm
        if use_llm:
            self.llm = LocalLLM(model_name=llm_model)

    async def adapt_page(self, html: str, target_profile: Dict[str, Any]) -> str:
        if not self.use_llm:
            return html

        prompt = f"""
[INST] Adapt the following HTML phishing page for a target with these attributes:
Language: {target_profile.get('language', 'en')}
Country: {target_profile.get('country', 'US')}
Interests: {target_profile.get('interests', [])}
Recent activity: {target_profile.get('recent_activity', 'none')}

Modify the page to include:
- Localized text (if needed)
- A relevant notification or promotion (e.g., a local discount, security alert)
- Keep all form actions and structure intact.

HTML:
{html[:5000]} ... [truncated]

[/INST]
"""
        loop = asyncio.get_event_loop()
        adapted = await loop.run_in_executor(None, self.llm.generate, prompt, 1000)
        return self._extract_html(adapted)

    def _extract_html(self, text: str) -> str:
        import re
        match = re.search(r'<html.*?>.*?</html>', text, re.DOTALL | re.IGNORECASE)
        if match:
            return match.group(0)
        match = re.search(r'<body.*?>.*?</body>', text, re.DOTALL | re.IGNORECASE)
        if match:
            return f"<html>{match.group(0)}</html>"
        return text
