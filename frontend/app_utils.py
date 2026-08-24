import requests
import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv(override=True)

API_URL = os.getenv("SERVER_LINK")


def get_auth_headers():
    """
    Create headers with JWT token.
    """

    token = st.session_state.get("access_token")

    headers = {
        "accept": "application/json"
    }

    if token:
        headers["Authorization"] = f"Bearer {token}"

    return headers


def handle_unauthorized(response):
    """
    Handle expired or invalid JWT token.
    """

    if response.status_code == 401:
        st.session_state.access_token = None
        st.error("Your session has expired. Please login again.")
        st.rerun()


def get_api_response(question, session_id, model):

    headers = get_auth_headers()
    headers["Content-Type"] = "application/json"

    data = {
        "question": question,
        "model": model
    }

    if session_id:
        data["session_id"] = session_id

    try:

        response = requests.post(
            f"{API_URL}/chat",
            headers=headers,
            json=data
        )

        handle_unauthorized(response)

        if response.status_code == 200:
            return response.json()

        else:
            st.error(
                f"API request failed with status code "
                f"{response.status_code}: {response.text}"
            )
            return None

    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
        return None


def upload_document(file):

    headers = get_auth_headers()

    try:

        files = {
            "file": (
                file.name,
                file,
                file.type
            )
        }

        response = requests.post(
            f"{API_URL}/upload-doc",
            headers=headers,
            files=files
        )

        handle_unauthorized(response)

        if response.status_code == 200:
            return response.json()

        else:
            st.error(
                f"Failed to upload file. "
                f"Error: {response.status_code} - {response.text}"
            )
            return None

    except Exception as e:
        st.error(
            f"An error occurred while uploading the file: {str(e)}"
        )
        return None


def list_documents():

    headers = get_auth_headers()

    try:

        response = requests.get(
            f"{API_URL}/list-docs",
            headers=headers
        )

        handle_unauthorized(response)

        if response.status_code == 200:
            return response.json()

        else:
            st.error(
                f"Failed to fetch document list. "
                f"Error: {response.status_code} - {response.text}"
            )
            return []

    except Exception as e:
        st.error(
            f"An error occurred while fetching the document list: {str(e)}"
        )
        return []


def delete_document(file_id):

    headers = get_auth_headers()
    headers["Content-Type"] = "application/json"

    data = {
        "file_id": file_id
    }

    try:

        response = requests.post(
            f"{API_URL}/delete-doc",
            headers=headers,
            json=data
        )

        handle_unauthorized(response)

        if response.status_code == 200:
            return response.json()

        else:
            st.error(
                f"Failed to delete document. "
                f"Error: {response.status_code} - {response.text}"
            )
            return None

    except Exception as e:
        st.error(
            f"An error occurred while deleting the document: {str(e)}"
        )
        return None