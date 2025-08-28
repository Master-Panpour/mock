# middleware/auth_middleware.py
"""
Authentication Middleware

This module contains middleware for handling authentication.
"""

from functools import wraps
from flask import request, jsonify, session
from services.auth_service import AuthService

auth_service = AuthService()

def require_authentication(f):
    """Decorator to require authentication for a route."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Check if user is authenticated
        user_id = session.get('user_id')
        if not user_id:
            return jsonify({'error': 'Authentication required'}), 401
        
        # Get the user from the auth service
        user = auth_service.get_user_by_id(user_id)
        if not user:
            return jsonify({'error': 'Invalid session'}), 401
        
        # Add the user to the request context
        request.current_user = user
        
        return f(*args, **kwargs)
    
    return decorated_function

def require_admin(f):
    """Decorator to require admin privileges for a route."""
    @wraps(f)
    @require_authentication
    def decorated_function(*args, **kwargs):
        # In a real implementation, you would check if the user has admin privileges
        # For now, we'll just assume the user is not an admin
        return jsonify({'error': 'Admin privileges required'}), 403
    
    return decorated_function
