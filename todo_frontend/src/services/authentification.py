"""
AuthService module to handle authentication requests.

This module provides functionalities to authenticate a user via a JWT-based system.
It includes methods for signing in and retrieving the currently authenticated user.
"""

from typing import Any, Dict, Optional
import requests
from todo_frontend.src.config import Settings

settings = Settings()


class AuthService:
    """
    A service class to manage user authentication.

    This class provides methods to authenticate users, obtain a JWT token,
    and retrieve user information based on the provided token.
    """

    def __init__(self):
        self.base_url = settings.API_URL

    def sign_in(self, username: str, password: str) -> Optional[Dict[str, Any]]:
        """
        Sends a request to authenticate and retrieve a JWT token.

        Args:
            username (str): The username.
            password (str): The password.

        Returns:
            Optional[Dict[str, Any]]: Response containing the JWT token, or None if authentication fails.
        """
        response = requests.post(
            f"{self.base_url}/sign-in",
            json={"username": username, "password": password},
            timeout=30,
        )

        if response.status_code == 200:
            return response.json()
        return None

    def get_current_user(self, token: str) -> Optional[Dict[str, str]]:
        """
        Retrieves the currently authenticated user based on their JWT token.

        Args:
            token (str): The JWT token.

        Returns:
            Optional[Dict[str, Any]]: Information about the user, or None if the token is invalid.
        """
        headers = {"Authorization": f"Bearer {token}"}

        response = requests.get(f"{self.base_url}/me", headers=headers, timeout=30)

        if response.status_code == 200:
            return response.json()
        return None
