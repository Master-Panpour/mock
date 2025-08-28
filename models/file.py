# models/file.py
"""
File Model

This module contains the data model for files.
"""

from typing import Optional
from datetime import datetime

class File:
    """Represents a file in the system."""
    def __init__(self, file_id: str, filename: str, content_type: str, size: int, 
                 upload_date: datetime, owner_id: str, file_path: str, 
                 description: Optional[str] = None):
        self.file_id = file_id
        self.filename = filename
        self.content_type = content_type
        self.size = size
        self.upload_date = upload_date
        self.owner_id = owner_id
        self.file_path = file_path
        self.description = description

    def to_dict(self):
        """Converts the File object to a dictionary."""
        return {
            "file_id": self.file_id,
            "filename": self.filename,
            "content_type": self.content_type,
            "size": self.size,
            "upload_date": self.upload_date.isoformat(),
            "owner_id": self.owner_id,
            "file_path": self.file_path,
            "description": self.description
        }
