# api/huggingface_client.py
"""
Hugging Face API Client Module

This module provides a client for interacting with the Hugging Face API.
It includes functions for sending requests to the API and handling responses.
"""

import requests
from typing import Dict, Any

# Set your Hugging Face API key here
HUGGINGFACE_API_KEY = "YOUR_API_KEY_HERE"

def send_request(model: str, inputs: str) -> Dict[str, Any]:
    """
    Sends a request to the Hugging Face API with the given inputs.

    Args:
        model (str): The model to use for the request.
        inputs (str): The input text to send to the model.

    Returns:
        Dict[str, Any]: The response from the API.
    """
    API_URL = f"https://api-inference.huggingface.co/models/{model}"
    headers = {"Authorization": f"Bearer {HUGGINGFACE_API_KEY}"}

    try:
        response = requests.post(API_URL, headers=headers, json={"inputs": inputs})
        response.raise_for_status()  # Raises an HTTPError for bad responses
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error sending request to Hugging Face API: {e}")
        return {"error": str(e)}
