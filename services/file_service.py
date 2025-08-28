# services/file_service.py
"""
File Service

This module contains the business logic for handling file operations.
"""

import os
from typing import Optional
from datetime import datetime
from models.file import File
from models.user import User

class FileService:
    """Service for managing file operations."""
    
    def __init__(self, upload_directory: str = "static/uploads"):
        self.upload_directory = upload_directory
        # Create the upload directory if it doesn't exist
        os.makedirs(self.upload_directory, exist_ok=True)
        # Create subdirectories for different file types
        os.makedirs(os.path.join(self.upload_directory, "images"), exist_ok=True)
        os.makedirs(os.path.join(self.upload_directory, "documents"), exist_ok=True)

    def save_file(self, file_data: bytes, filename: str, content_type: str, owner: User, 
                  description: Optional[str] = None) -> File:
        """Saves a file and returns a File object."""
        import uuid
        
        # Determine the subdirectory based on content type
        if content_type.startswith("image/"):
            subdir = "images"
        else:
            subdir = "documents"
        
        # Generate a unique filename
        unique_filename = f"{uuid.uuid4()}_{filename}"
        file_path = os.path.join(self.upload_directory, subdir, unique_filename)
        
        # Save the file
        with open(file_path, "wb") as f:
            f.write(file_data)
        
        # Create and return a File object
        file_id = str(uuid.uuid4())
        file_size = len(file_data)
        upload_date = datetime.now()
        
        return File(
            file_id=file_id,
            filename=filename,
            content_type=content_type,
            size=file_size,
            upload_date=upload_date,
            owner_id=owner.user_id,
            file_path=file_path,
            description=description
        )

    def get_file(self, file_id: str) -> Optional[File]:
        """Retrieves a file by its ID."""
        # In a real implementation, this would query a database
        # For now, we'll just return None to indicate the file wasn't found
        return None

    def delete_file(self, file_id: str) -> bool:
        """Deletes a file by its ID."""
        # In a real implementation, this would delete from storage and database
        # For now, we'll just return True to indicate success
        return True

    def list_files(self, owner_id: str) -> list:
        """Lists all files for a specific owner."""
        # In a real implementation, this would query a database
        # For now, we'll just return an empty list
        return []
