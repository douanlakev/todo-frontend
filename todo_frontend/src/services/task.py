"""
TaskService module to manage tasks.

This module provides functionalities to create, retrieve, and delete tasks
for a given user via a REST API.
"""

from uuid import UUID
from typing import Any, Dict, Optional
import datetime
import pandas as pd
import requests
from todo_frontend.src.config import Settings
import logging

settings = Settings()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(),
    ],
)

logger = logging.getLogger(__name__)


class TaskService:
    """
    A service class to manage tasks for users.

    This class provides methods to create tasks, retrieve tasks for a user,
    and delete tasks using a REST API.
    """

    def __init__(self):
        self.base_url = settings.API_URL

    def create_task(
        self,
        username: str,
        title: str,
        description: str,
        status: str,
        priority: int,
        due_date: datetime.date,
        jwt_token: str,
    ) -> Optional[Dict[str, Any]]:
        """
        Creates a new task for a given user.

        Args:
            username (str): The username of the task owner.
            title (str): The title of the task.
            description (str): A detailed description of the task.
            status (str): The status of the task (e.g., "pending", "completed").
            priority (int): The priority level of the task.
            due_date (datetime.date): The due date of the task.
            jwt_token (str): The JWT token for authentication.

        Returns:
            Optional[Dict[str, Any]]: The created task details if successful, otherwise None.
        """
        response = requests.post(
            f"{self.base_url}/users/{username}/tasks",
            json={
                "title": title,
                "description": description,
                "status": status,
                "priority": priority,
                "due_date": due_date.strftime("%Y-%m-%d"),
            },
            headers={"Authorization": f"Bearer {jwt_token}"},
            timeout=30,
        )

        if response.status_code == 200:
            logger.info("New task successfully created")
            return response.json()
        return None

    def get_users_tasks(self, username: str, jwt_token: str) -> Optional[pd.DataFrame]:
        """
        Retrieves all tasks associated with a given user.

        Args:
            username (str): The username whose tasks should be retrieved.
            jwt_token (str): The JWT token for authentication.

        Returns:
            Optional[pd.DataFrame]: A DataFrame containing the user's tasks if successful, otherwise None.
        """
        response = requests.get(
            f"{self.base_url}/users/{username}",
            headers={"Authorization": f"Bearer {jwt_token}"},
            timeout=30,
        )
        if response.status_code == 200:
            id = response.json()["id"]
            tasks = requests.get(
                f"{self.base_url}/users/{id}/tasks",
                headers={"Authorization": f"Bearer {jwt_token}"},
                timeout=30,
            )
        else:
            logger.error(
                "An error occured while trying to fetch the tasks of users %s", username
            )
            return None

        if tasks.status_code == 200:
            output = tasks.json()
            if output:
                data = pd.DataFrame(output)
                data = data.loc[
                    :,
                    [
                        "id",
                        "title",
                        "description",
                        "status",
                        "priority",
                        "created_at",
                        "due_date",
                    ],
                ]
                logger.info("Fetch tasks of users %s completed.", username)
                return data
        return None

    def delete_task(self, task_id: UUID, jwt_token: str) -> bool:
        """
        Deletes a task by its ID.

        Args:
            task_id (UUID): The unique identifier of the task to be deleted.
            jwt_token (str): The JWT token for authentication.

        Returns:
            bool: True if the task was successfully deleted, otherwise False.
        """
        response = requests.delete(
            f"{self.base_url}/tasks/{task_id}",
            headers={"Authorization": f"Bearer {jwt_token}"},
            timeout=30,
        )
        if response.status_code == 200:
            logger.info("Task with id %s successfully deleted", task_id)
            return True
        else:
            logger.error("An error occured when deleting tasks")
