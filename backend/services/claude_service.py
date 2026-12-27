"""
LLM API service wrapper for VivaCode multi-agent system.
Uses Google Gemini (free tier) for AI responses.
Provides a unified interface to call the LLM with different system prompts.
"""

import os
from typing import Optional
import google.generativeai as genai

_model = None


def _get_model():
    """Get or create the Gemini model singleton."""
    global _model
    if _model is None:
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key or api_key == "your-api-key-here":
            raise ValueError(
                "GOOGLE_API_KEY is not configured. "
                "Please set it in backend/.env\n"
                "Get a free key at: https://aistudio.google.com/apikey"
            )
        genai.configure(api_key=api_key)
        _model = genai.GenerativeModel("gemini-2.0-flash")
    return _model


async def call_claude(
    system_prompt: str,
    user_message: str,
    conversation_history: list[dict] | None = None,
    max_tokens: int = 2048,
    temperature: float = 0.7,
) -> str:
    """
    Call Google Gemini API with a system prompt and user message.

    Function name kept as call_claude for backward compatibility with agents.

    Args:
        system_prompt: The system prompt defining agent behavior
        user_message: The user's message/query
        conversation_history: Optional list of previous messages
        max_tokens: Maximum tokens in response
        temperature: Temperature for response generation

    Returns:
        Gemini's response text
    """
    model = _get_model()

    # Build the full prompt with system instructions + conversation history
    parts = [f"[System Instructions]\n{system_prompt}\n\n"]

    if conversation_history:
        for msg in conversation_history:
            role = "User" if msg.get("role") == "user" else "Assistant"
            parts.append(f"{role}: {msg.get('content', '')}\n")

    parts.append(f"User: {user_message}")

    full_prompt = "\n".join(parts)

    response = model.generate_content(
        full_prompt,
        generation_config=genai.types.GenerationConfig(
            max_output_tokens=max_tokens,
            temperature=temperature,
        ),
    )

    return response.text


def is_api_configured() -> bool:
    """Check if the Google Gemini API key is properly configured."""
    api_key = os.getenv("GOOGLE_API_KEY")
    return bool(api_key and api_key != "your-api-key-here")
