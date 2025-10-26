import os
from PIL import Image
import pandas as pd
import streamlit as st
from todo_frontend.src.config import Settings
from todo_frontend.src.services.authentification import AuthService
from todo_frontend.src.services.task import TaskService
from todo_frontend.src.services.user import UserService

settings = Settings()


def page_setup() -> None:
    """
    Configures the Streamlit page settings.

    This function sets the page title, icon, layout, and sidebar state.
    """
    st.set_page_config(
        page_title="Todo list",
        page_icon=Image.open(os.path.abspath(settings.IMG_DIR_PATH + "todo.png")),
        layout="wide",
        initial_sidebar_state="expanded",
    )


def create_account_form():
    """
    Displays the user account creation form.

    This form allows users to create a new account by providing a username, email, and password.
    Upon successful submission, a new user is registered.
    """
    with st.form(key="create_account", clear_on_submit=True):
        username = st.text_input(label="Username")
        email = st.text_input(label="Email")
        password = st.text_input(label="Password", type="password")
        role = "USER"
        btn = st.form_submit_button(
            "Create Account", type="primary", use_container_width=True
        )

        if btn:
            user_service = UserService()
            result = user_service.create(username, email, password, role)
            if result:
                st.info(f"User {username} successfully created", icon="⚠️")


def sign_in_form():
    """
    Displays the user login form.

    This form allows users to log in by entering their username and password.
    Upon successful authentication, session state variables are updated with user credentials.
    """
    with st.form(key="login_page", clear_on_submit=True):
        identifiant = st.text_input(label="Username")
        password = st.text_input(label="Password", type="password")
        btn = st.form_submit_button("Submit", type="primary", use_container_width=True)

        if btn:
            authentification = AuthService()
            output = authentification.sign_in(identifiant, password)
            if output:
                st.session_state["username"] = identifiant
                st.session_state["token"] = output["access_token"]
                st.rerun()
            else:
                st.warning("Invalid username/email", icon="⚠️")


def create_task():
    """
    Displays the task creation form.

    Users can enter a task title, description, status, priority, and due date.
    Upon submission, the task is created and associated with the logged-in user.
    """
    with st.form(key="create_task", clear_on_submit=True):

        title = st.text_input(label="title")
        description = st.text_input(label="description")
        status = st.selectbox(
            label="status", options=["todo", "in_progress", "done"], index=0
        )
        priority = st.slider("priority", min_value=1, max_value=5, value=1)
        due_date = st.date_input("due_date", value=None)

        btn = st.form_submit_button(
            "Create task", type="primary", use_container_width=True
        )
        if btn:
            task_service = TaskService()
            output = task_service.create_task(
                username=st.session_state["username"],
                title=title,
                description=description,
                priority=priority,
                due_date=due_date,
                status=status,
                jwt_token=st.session_state["token"],
            )
            if output:
                st.info("You've successfully created a new task", icon="⚠️")


def display_task():
    """
    Retrieves and displays the user's tasks.

    This function fetches tasks associated with the logged-in user and presents them
    in an interactive table. If no tasks are found, a warning message is displayed.
    """
    task_service = TaskService()

    data = task_service.get_users_tasks(
        st.session_state["username"], jwt_token=st.session_state["token"]
    )

    if isinstance(data, pd.DataFrame):
        st.data_editor(data, use_container_width=True)
    else:
        st.warning("Any task available", icon="⚠️")


def delete_task():
    """
    Displays the task deletion form.

    Users can input a task ID to delete a specific task.
    Upon successful deletion, a confirmation message is displayed.
    """
    task_service = TaskService()

    with st.form(key="delete_task", clear_on_submit=True):
        task_id = st.text_input(label="task id")
        btn = st.form_submit_button(
            "Delete task", type="primary", use_container_width=True
        )
        if btn:
            task_service = TaskService()
            out = task_service.delete_task(task_id, st.session_state["token"])
            if out:
                st.info("Task successfully deleted")


def login():
    """
    Displays the authentication section.

    This section provides two tabs:
    - "Create new account": Allows users to create an account.
    - "Login": Allows users to sign in.
    """
    _, mid_co, _ = st.columns([1, 3, 1])
    st.text(" ")
    st.text(" ")
    with mid_co:
        st.markdown(
            "<h3 style='color:green;'>👋 Bienvenue sur Todo App !</h3>",
            unsafe_allow_html=True
        )
    with mid_co.expander("**Authentification**"):
        create, sign = st.tabs(["📈 Create new account", "🗃 Login"])
        with create:
            create_account_form()
        with sign:
            sign_in_form()


def task_manager():
    """
    Displays the task management section.

    This section provides three tabs:
    - "Create task": Enables users to create a new task.
    - "Display task": Fetches and displays the user's tasks when a button is clicked.
    - "Delete task": Allows users to delete a task by entering its ID.
    """
    _, mid_co, _ = st.columns([1, 6, 1])
    st.text(" ")
    st.text(" ")
    with mid_co.expander("**Task Manager**"):
        create, display, delete = st.tabs(
            ["Create task", "Display task", "Delete Task"]
        )
        with create:
            create_task()
        with display:
            btn = st.button("Show tasks", use_container_width=True)
            if btn:
                display_task()
        with delete:
            delete_task()
