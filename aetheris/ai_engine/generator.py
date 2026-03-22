"""Generate lure content using LLM."""
from typing import Dict
from .models.local_llm import LocalLLM

class LureGenerator:
    def __init__(self, use_llm: bool = True, llm_model: str = "mistralai/Mistral-7B-Instruct-v0.2"):
        self.use_llm = use_llm
        if use_llm:
            self.llm = LocalLLM(model_name=llm_model)

    def generate(self, profile: Dict, lure_type: str) -> Dict:
        """Generate subject and body for lure."""
        prompt = self._build_prompt(profile, lure_type)
        text = self.llm.generate(prompt, max_new_tokens=300) if self.use_llm else self._fallback_lure(profile, lure_type)
        return {
            'subject': text.split('\n')[0] if 'subject' in lure_type else "Important message",
            'body': text
        }

    def _build_prompt(self, profile: Dict, lure_type: str) -> str:
        return f"""
[INST] Create a {lure_type} message for:
Name: {profile.get('name', '')}
Company: {profile.get('company', '')}
Include a sense of urgency and a call-to-action. Use [LINK] as placeholder.
[/INST]
"""

    def _fallback_lure(self, profile: Dict, lure_type: str) -> str:
        return f"Hello {profile.get('name')},\n\nPlease verify your account by clicking [LINK].\n\nRegards,\nIT Security"
