import streamlit as st
from todo_frontend.src.utils.session_state import load_streamlit_session_state
from todo_frontend.src.utils import display_pages

try:

    display_pages.page_setup()

    load_streamlit_session_state()

    if not st.session_state["username"]:
        display_pages.login()

    if st.session_state["username"]:
        display_pages.task_manager()

except Exception as ex:
    st.error(ex)
