"""Generate unique HTML fingerprints using AI or random mutation."""
import asyncio
import random
import re
import logging
from typing import Optional
from .models.local_llm import LocalLLM

logger = logging.getLogger(__name__)

class DynamicFingerprintGenerator:
    def __init__(self, use_llm: bool = True):
        self.use_llm = use_llm
        if use_llm:
            self.llm = LocalLLM(model_name="microsoft/phi-2")

    async def generate_unique_html(self, original_html: str) -> str:
        if self.use_llm:
            return await self._llm_variation(original_html)
        else:
            return self._random_mutation(original_html)

    async def _llm_variation(self, html: str) -> str:
        prompt = f"""
[INST] Generate a unique variation of the following HTML code.
Keep the functionality identical (forms, scripts, structure) but change:
- Whitespace, indentation
- Attribute order
- Add harmless comments
- Rename CSS class names (but keep styles)
- Add/remove optional meta tags
Do not change the visible content or form actions.

HTML:
{html[:5000]}

[/INST]
"""
        loop = asyncio.get_event_loop()
        variation = await loop.run_in_executor(None, self.llm.generate, prompt, 2000)
        return self._extract_html(variation)

    def _random_mutation(self, html: str) -> str:
        # Add random comment
        comment = f"<!-- {self._random_string(30)} -->"
        html = html.replace('</body>', comment + '</body>')
        # Randomize class order
        def randomize_class(match):
            tag = match.group(0)
            class_match = re.search(r'class="([^"]+)"', tag)
            if class_match:
                classes = class_match.group(1).split()
                random.shuffle(classes)
                new_class = ' '.join(classes)
                tag = tag.replace(class_match.group(0), f'class="{new_class}"')
            return tag
        html = re.sub(r'<[^>]+>', randomize_class, html)
        return html

    def _random_string(self, length: int) -> str:
        return ''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=length))

    def _extract_html(self, text: str) -> str:
        match = re.search(r'<html.*?>.*?</html>', text, re.DOTALL | re.IGNORECASE)
        if match:
            return match.group(0)
        match = re.search(r'<body.*?>.*?</body>', text, re.DOTALL | re.IGNORECASE)
        if match:
            return f"<html>{match.group(0)}</html>"
        return text
