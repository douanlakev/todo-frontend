"""
UserService module to manage user-related operations.

This module provides functionalities to create users via a REST API.
"""

import logging
from typing import Any, Dict, Optional
import requests
from todo_frontend.src.config import Settings

settings = Settings()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(),
    ],
)

logger = logging.getLogger(__name__)


class UserService:
    """
    A service class to manage user-related operations.

    This class provides methods to create users using a REST API.
    """

    def __init__(self):
        self.base_url = settings.API_URL

    def create(
        self, username: str, email: str, password: str, role: str
    ) -> Optional[Dict[str, Any]]:
        """
        Creates a new user account.

        Args:
            username (str): The username of the new user.
            email (str): The email address of the new user.
            password (str): The password for the user account.
            role (str): The role assigned to the user.

        Returns:
            Optional[Dict[str, Any]]: The response containing the created user details if successful, otherwise None.
        """
        response = requests.post(
            f"{self.base_url}/users",
            json={
                "role": role,
                "username": username,
                "email": email,
                "password": password,
            },
            timeout=30,
        )

        if response.status_code == 200:
            logger.info("New task successfuly created")
            return response.json()
        else:
            logger.error("An error occured while trying to created new task")
        return None
