# api/openai_client.py
"""
OpenAI API Client Module

This module provides a client for interacting with the OpenAI API.
It includes functions for sending requests to the API and handling responses.
"""

import openai
from typing import Dict, Any

# Set your OpenAI API key here
OPENAI_API_KEY = "YOUR_API_KEY_HERE"

def send_request(prompt: str, model: str = "text-davinci-003") -> Dict[str, Any]:
    """
    Sends a request to the OpenAI API with the given prompt.

    Args:
        prompt (str): The prompt to send to the API.
        model (str): The model to use for the request. Defaults to "text-davinci-003".

    Returns:
        Dict[str, Any]: The response from the API.
    """
    openai.api_key = OPENAI_API_KEY
    try:
        response = openai.Completion.create(
            engine=model,
            prompt=prompt,
            max_tokens=150
        )
        return response
    except Exception as e:
        print(f"Error sending request to OpenAI API: {e}")
        return {"error": str(e)}
