import streamlit as st

def is_logged_in() -> bool:
    """Checks if the user has a valid active JWT session token."""
    return "token" in st.session_state and st.session_state["token"] is not None

def logout():
    """Clears all session variables to execute clean user logout."""
    st.session_state["token"] = None
    st.session_state["user"] = None
    st.session_state["selected_category"] = None
    st.session_state["query_results"] = None
    st.session_state["product_id"] = None
    st.session_state["compare_list"] = []
