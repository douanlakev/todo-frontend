"""
utils fonction to load session state variables
"""

import streamlit as st
from todo_frontend.src.config import Settings


def load_streamlit_session_state() -> None:
    """
    Initialize all session state that will be use
    """

    settings = Settings()

    if "api_url" not in st.session_state:
        st.session_state["configuration"] = settings.API_URL

    if "username" not in st.session_state:
        st.session_state["username"] = None

    if "token" not in st.session_state:
        st.session_state["token"] = None
