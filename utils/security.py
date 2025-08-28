# utils/security.py
"""
Security Utilities

This module contains utility functions for security-related operations.
"""

import re
import secrets
import hashlib
from typing import Optional

def sanitize_input(input_str: str) -> str:
    """Sanitizes user input to prevent XSS attacks."""
    # Remove HTML tags
    sanitized = re.sub(r'<[^>]*>', '', input_str)
    # Escape special characters
    sanitized = sanitized.replace('&', '&amp;').replace('<', '<').replace('>', '>')
    return sanitized

def generate_csrf_token() -> str:
    """Generates a CSRF token."""
    return secrets.token_hex(16)

def verify_csrf_token(token: str, expected_token: str) -> bool:
    """Verifies a CSRF token."""
    return secrets.compare_digest(token, expected_token)

def hash_password(password: str, salt: Optional[str] = None) -> tuple:
    """Hashes a password with a salt."""
    if salt is None:
        salt = secrets.token_hex(16)
    
    password_hash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt.encode('utf-8'), 100000)
    return salt, password_hash.hex()

def check_password(password: str, salt: str, password_hash: str) -> bool:
    """Checks if a password matches its hash."""
    _, new_hash = hash_password(password, salt)
    return secrets.compare_digest(new_hash, password_hash)

def is_safe_redirect_url(url: str, allowed_domains: list) -> bool:
    """Checks if a redirect URL is safe."""
    from urllib.parse import urlparse
    
    parsed = urlparse(url)
    if not parsed.netloc:
        # Relative URL is safe
        return True
    
    # Check if the domain is in the allowed list
    return any(parsed.netloc.endswith(domain) for domain in allowed_domains)
