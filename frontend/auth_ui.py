import requests
import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv(override=True)


API_URL = os.getenv("SERVER_LINK")


def show_auth():

    login_tab, signup_tab = st.tabs([
        "Login",
        "Sign Up"
    ])


    with login_tab:

        st.subheader("Login")

        username = st.text_input(
            "Username",
            key="login_username"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button(
            "Login",
            use_container_width=True,
            key="login_button"
        ):

            try:

                response = requests.post(
                    f"{API_URL}/login",
                    json={
                        "username": username,
                        "password": password
                    }
                )

                if response.status_code == 200:

                    data = response.json()

                    st.session_state.access_token = (
                        data["access_token"]
                    )

                    st.session_state.username = username

                    st.rerun()

                else:

                    st.error(
                        response.json().get(
                            "detail",
                            "Login failed"
                        )
                    )

            except requests.exceptions.ConnectionError:

                st.error(
                    "Cannot connect to the backend."
                )



    with signup_tab:

        st.subheader("Create Account")

        username = st.text_input(
            "Username",
            key="signup_username"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="signup_password"
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password",
            key="confirm_password"
        )

        if st.button(
            "Create Account",
            use_container_width=True,
            key="signup_button"
        ):

            if not username.strip():

                st.error("Please enter a username.")

            elif not password:

                st.error("Please enter a password.")

            elif password != confirm_password:

                st.error("Passwords do not match.")

            else:

                try:

                    response = requests.post(
                        f"{API_URL}/signup",
                        json={
                            "username": username,
                            "password": password
                        }
                    )

                    if response.status_code == 200:

                        st.success(
                            "Account created successfully. "
                            "You can now log in."
                        )

                    else:

                        st.error(
                            response.json().get(
                                "detail",
                                "Signup failed"
                            )
                        )

                except requests.exceptions.ConnectionError:

                    st.error(
                        "Please try again after some time."
                    )