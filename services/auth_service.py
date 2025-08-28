# services/auth_service.py
"""
Authentication Service

This module contains the business logic for handling user authentication.
"""

import hashlib
import secrets
from typing import Optional
from models.user import User

class AuthService:
    """Service for managing user authentication."""
    
    def __init__(self):
        # In a real implementation, this would be a database
        self.users = {}

    def register_user(self, username: str, email: str, password: str) -> User:
        """Registers a new user."""
        # Check if user already exists
        if email in [user.email for user in self.users.values()]:
            raise ValueError("User with this email already exists")
        
        # Hash the password
        salt = secrets.token_hex(16)
        password_hash = self._hash_password(password, salt)
        
        # Create and store the user
        import uuid
        user_id = str(uuid.uuid4())
        user = User(user_id, username, email, f"{salt}:{password_hash}")
        self.users[user_id] = user
        
        return user

    def authenticate_user(self, email: str, password: str) -> Optional[User]:
        """Authenticates a user."""
        # Find the user by email
        user = next((u for u in self.users.values() if u.email == email), None)
        if not user:
            return None
        
        # Verify the password
        salt, stored_hash = user.password_hash.split(":")
        password_hash = self._hash_password(password, salt)
        
        if password_hash == stored_hash:
            return user
        return None

    def _hash_password(self, password: str, salt: str) -> str:
        """Hashes a password with a salt."""
        return hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt.encode('utf-8'), 100000).hex()

    def get_user_by_id(self, user_id: str) -> Optional[User]:
        """Retrieves a user by their ID."""
        return self.users.get(user_id)
