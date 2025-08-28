# utils/validators.py
"""
Input Validation Utilities

This module contains utility functions for validating user input.
"""

import re

def is_valid_email(email: str) -> bool:
    """Validates an email address."""
    email_regex = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return re.match(email_regex, email) is not None

def is_strong_password(password: str) -> bool:
    """Checks if a password is strong."""
    return (len(password) >= 8 and
            re.search(r'[A-Z]', password) and
            re.search(r'[a-z]', password) and
            re.search(r'[0-9]', password) and
            re.search(r'[!@#$%^&*(),.?":{}|<>]', password))

def validate_username(username: str) -> bool:
    """Validates a username."""
    return len(username) >= 3 and len(username) <= 20 and username.isalnum()
