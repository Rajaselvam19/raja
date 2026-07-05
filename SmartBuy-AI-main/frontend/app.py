import streamlit as st
import time
from styles import apply_styles
from utils import api_client, auth_helper

st.set_page_config(
    page_title="SmartBuy AI - Login",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Apply premium styling
apply_styles()

# Initialize session state variables
if "token" not in st.session_state:
    st.session_state["token"] = None
if "user" not in st.session_state:
    st.session_state["user"] = None
if "selected_category" not in st.session_state:
    st.session_state["selected_category"] = None
if "query_results" not in st.session_state:
    st.session_state["query_results"] = None
if "product_id" not in st.session_state:
    st.session_state["product_id"] = None
if "compare_list" not in st.session_state:
    st.session_state["compare_list"] = []

# Redirect to dashboard if already logged in
if auth_helper.is_logged_in() and st.session_state["user"] is not None:
    st.switch_page("pages/1_Dashboard.py")

# App Header
st.markdown("<h1 style='text-align: center; color: #7C3AED; font-size: 3rem; margin-bottom: 5px;'>SmartBuy AI</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #94A3B8; font-size: 1.2rem; margin-bottom: 40px;'>Your AI-Powered Intelligent Shopping Companion</p>", unsafe_allow_html=True)

# Main Authentication Form
col1, col2, col3 = st.columns([1, 1.8, 1])

with col2:
    tab1, tab2 = st.tabs(["🔐 Login", "📝 Create Account"])
    
    with tab1:
        st.markdown("<h3 style='margin-bottom: 20px;'>Welcome Back!</h3>", unsafe_allow_html=True)
        login_email = st.text_input("Email Address", key="login_email_input", placeholder="name@example.com")
        login_password = st.text_input("Password", type="password", key="login_pass_input", placeholder="••••••••")
        
        if st.button("Sign In", use_container_width=True):
            if not login_email or not login_password:
                st.error("Please fill in all fields.")
            else:
                with st.spinner("Authenticating..."):
                    token = api_client.login(login_email, login_password)
                    if token:
                        user_info = api_client.get_me()
                        if user_info:
                            st.session_state["user"] = user_info
                            st.success("Login successful! Redirecting...")
                            time.sleep(1.2)
                            st.switch_page("pages/1_Dashboard.py")
                        else:
                            st.error("Failed to load user profile info.")
                    else:
                        st.error("Incorrect email or password. Please try again.")
                        
    with tab2:
        st.markdown("<h3 style='margin-bottom: 20px;'>Register Profile</h3>", unsafe_allow_html=True)
        reg_name = st.text_input("Full Name", key="reg_name_input", placeholder="John Doe")
        reg_email = st.text_input("Email Address", key="reg_email_input", placeholder="john@example.com")
        reg_password = st.text_input("Password", type="password", key="reg_pass_input", placeholder="At least 6 characters")
        
        if st.button("Sign Up", use_container_width=True):
            if not reg_name or not reg_email or not reg_password:
                st.error("Please fill in all fields.")
            elif len(reg_password) < 6:
                st.error("Password must be at least 6 characters long.")
            else:
                with st.spinner("Creating profile..."):
                    success = api_client.register(reg_name, reg_email, reg_password)
                    if success:
                        st.success("Account created successfully! You can now switch to the Login tab.")
                    else:
                        st.error("Email address already registered, or registration failed.")
