# services/chat_service.py
"""
Chat Service

This module contains the business logic for handling conversations and chat interactions.
"""

from typing import List, Dict, Any
from models.conversation import Conversation
from models.user import User
from api.openai_client import send_request as send_openai_request
from api.huggingface_client import send_request as send_huggingface_request

class ChatService:
    """Service for managing chat conversations."""
    
    def __init__(self):
        self.conversations: Dict[str, Conversation] = {}

    def create_conversation(self, user: User) -> str:
        """Creates a new conversation for a user."""
        import uuid
        conversation_id = str(uuid.uuid4())
        self.conversations[conversation_id] = Conversation(conversation_id, user)
        return conversation_id

    def add_message(self, conversation_id: str, role: str, content: str):
        """Adds a message to a conversation."""
        if conversation_id in self.conversations:
            self.conversations[conversation_id].add_message(role, content)

    def get_response(self, conversation_id: str, user_input: str) -> str:
        """Gets a response from an AI model for the user input."""
        # Try OpenAI first
        try:
            response = send_openai_request(user_input)
            if "error" not in response:
                return response["choices"][0]["text"].strip()
        except Exception as e:
            print(f"OpenAI request failed: {e}")

        # Fallback to Hugging Face
        try:
            response = send_huggingface_request("gpt2", user_input)
            if "error" not in response:
                return response[0]["generated_text"]
        except Exception as e:
            print(f"Hugging Face request failed: {e}")

        return "Sorry, I'm unable to generate a response at the moment."

    def get_conversation_history(self, conversation_id: str) -> List[Dict[str, Any]]:
        """Returns the conversation history."""
        if conversation_id in self.conversations:
            return self.conversations[conversation_id].messages
        return []
