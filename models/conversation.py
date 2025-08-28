# models/conversation.py
"""
Conversation Model

This module contains the data model for conversations.
"""

from typing import List, Dict, Any
from models.user import User

class Conversation:
    """Represents a conversation in the system."""
    def __init__(self, conversation_id: str, user: User, messages: List[Dict[str, Any]] = None):
        self.conversation_id = conversation_id
        self.user = user
        self.messages = messages or []

    def add_message(self, role: str, content: str):
        """Adds a message to the conversation."""
        self.messages.append({"role": role, "content": content})

    def to_dict(self):
        """Converts the Conversation object to a dictionary."""
        return {
            "conversation_id": self.conversation_id,
            "user": self.user.to_dict(),
            "messages": self.messages
        }
