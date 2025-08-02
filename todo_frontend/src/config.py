"""Base settings class contains only important fields."""

import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()


class Settings(BaseSettings):
    """
    A class to manage application settings.

    This class loads configuration values from environment variables and defines
    key settings used throughout the application.
    """

    PROJECT_NAME: str = "todo frontend"
    API_URL: str = os.getenv("API_URL")
    PACKAGE_DIR: str = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    IMG_DIR_PATH: str = PACKAGE_DIR + "/todo_frontend/src/assets/"

    class Config:
        case_sensitive = True
