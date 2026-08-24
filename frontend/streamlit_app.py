import streamlit as st
from auth_ui import show_auth
from sidebar import display_sidebar
from chat_interface import display_chat_interface

st.title("Knowva (Your knowledge, instantly accessible)")

# Initialize session state variables
if "access_token" not in st.session_state:
    st.session_state.access_token = None

if st.session_state.access_token:
    display_sidebar()
    display_chat_interface()
else:
    show_auth()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "session_id" not in st.session_state:
    st.session_state.session_id = None

# Display the sidebar
#display_sidebar()
# Display the chat interface
#display_chat_interface()