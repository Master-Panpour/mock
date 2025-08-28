# middleware/security_middleware.py
"""
Security Middleware

This module contains middleware for handling security-related operations.
"""

from flask import request, jsonify, session
from utils.security import sanitize_input, generate_csrf_token, verify_csrf_token
import secrets

def sanitize_inputs():
    """Middleware to sanitize all input data."""
    if request.method in ['POST', 'PUT', 'PATCH']:
        # Sanitize form data
        if request.form:
            sanitized_form = {}
            for key, value in request.form.items():
                sanitized_form[key] = sanitize_input(value)
            request.sanitized_form = sanitized_form
        
        # Sanitize JSON data
        if request.is_json:
            data = request.get_json()
            if data:
                sanitized_data = {}
                for key, value in data.items():
                    if isinstance(value, str):
                        sanitized_data[key] = sanitize_input(value)
                    else:
                        sanitized_data[key] = value
                request.sanitized_json = sanitized_data

def generate_csrfProtection():
    """Middleware to generate CSRF protection tokens."""
    if 'csrf_token' not in session:
        session['csrf_token'] = generate_csrf_token()

def verify_csrfProtection():
    """Middleware to verify CSRF protection tokens."""
    if request.method in ['POST', 'PUT', 'DELETE']:
        token = request.form.get('csrf_token') or request.headers.get('X-CSRF-Token')
        if not token or not verify_csrf_token(token, session.get('csrf_token', '')):
            return jsonify({'error': 'Invalid CSRF token'}), 400

def rate_limit(f):
