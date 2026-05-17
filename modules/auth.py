import streamlit as st
import utils.auth_utils as auth_utils

def render_login():
    st.markdown("<h2 class='neon-text-blue'>Login to Your Account</h2>", unsafe_allow_html=True)
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submit_btn = st.form_submit_button("Login")
        
        if submit_btn:
            if username and password:
                success, result = auth_utils.verify_user(username, password)
                if success:
                    st.session_state["user_id"] = result[0]
                    st.session_state["username"] = result[1]
                    st.success("Login successful!")
                    st.rerun()
                else:
                    st.error(result)
            else:
                st.warning("Please fill in all fields.")

def render_signup():
    st.markdown("<h2 class='neon-text-purple'>Create an Account</h2>", unsafe_allow_html=True)
    with st.form("signup_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")
        submit_btn = st.form_submit_button("Sign Up")
        
        if submit_btn:
            if username and password and confirm_password:
                if password == confirm_password:
                    success, message = auth_utils.create_user(username, password)
                    if success:
                        st.success(message + " You can now login.")
                    else:
                        st.error(message)
                else:
                    st.warning("Passwords do not match.")
            else:
                st.warning("Please fill in all fields.")
