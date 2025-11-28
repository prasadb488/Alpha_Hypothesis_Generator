"""Lightweight LLM client wrapper. Uses Gemini AI as default provider via `GOOGLE_API_KEY` env var."""
import os
import json
from dotenv import load_dotenv

load_dotenv()


def call_llm(prompt: str, provider: str = 'gemini', model: str = None) -> str:
    """Call configured LLM provider and return raw text response.

    This is a minimal placeholder. Extend to handle streaming, retries, and rate limits.
    """
    if provider == 'gemini':
        try:
            import google.generativeai as genai
        except Exception as e:
            raise RuntimeError('google-generativeai package not installed') from e
        api_key = os.getenv('GOOGLE_API_KEY')
        if not api_key:
            raise RuntimeError('Set GOOGLE_API_KEY environment variable')
        
        genai.configure(api_key=api_key)
        model_name = model or os.environ.get('LLM_MODEL') or 'gemini-2.0-flash'
        model = genai.GenerativeModel(model_name)
        resp = model.generate_content(
            prompt,
            generation_config=genai.types.GenerationConfig(
                max_output_tokens=800,
                temperature=0.2
            )
        )
        return resp.text
    else:
        raise NotImplementedError('Only gemini provider implemented in this scaffold')
