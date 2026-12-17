"""Groq LLM interface (OpenAI-compatible), token-bucket rate limiter, and 429 retry.

Day 1 & Day 6 Deliverable:
- Thin swappable LLM wrapper using openai SDK pointed at Groq base_url
- Client-side token-bucket limiter
- HTTP 429 retry with retry-after backoff
- Malformed tool-call Pydantic validation + retry feedback
"""
