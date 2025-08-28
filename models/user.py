# models/user.py
"""
User Model

This module contains the data model for users.
"""

class User:
    """Represents a user in the system."""
    def __init__(self, user_id: str, username: str, email: str, password_hash: str):
        self.user_id = user_id
        self.username = username
        self.email = email
        self.password_hash = password_hash

    def to_dict(self):
        """Converts the User object to a dictionary."""
        return {
            "user_id": self.user_id,
            "username": self.username,
            "email": self.email
            # Note: password_hash is not included for security reasons
        }
