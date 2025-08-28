# config.py
"""
Configuration settings for the AI-Powered Application.

This module contains configuration variables and settings for the application.
"""

import os

class Config:
    """Base configuration class."""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your_default_secret_key'
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY') or 'your_openai_api_key'
    HUGGINGFACE_API_KEY = os.environ.get('HUGGINGFACE_API_KEY') or 'your_huggingface_api_key'
    DEBUG = os.environ.get('DEBUG', 'False') == 'True'
    # Add other configuration variables as needed
