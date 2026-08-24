# Knowva

**Your knowledge, instantly accessible.**

![Status](https://img.shields.io/badge/status-active-brightgreen)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![FastAPI](https://img.shields.io/badge/backend-FastAPI-009688)
![Streamlit](https://img.shields.io/badge/frontend-Streamlit-FF4B4B)
![License](https://img.shields.io/badge/license-Educational-lightgrey)

Knowva is an AI-powered Retrieval-Augmented Generation (RAG) application that lets users upload their own documents and ask questions answered directly from that knowledge base. It combines a FastAPI backend, a Streamlit frontend, ChromaDB vector storage, JWT authentication, and an LLM-powered retrieval pipeline into a single, self-hosted chat experience.

---

## Screenshots

**Login / Sign Up**

Secure, JWT-backed authentication gates access to the chat interface and each user's document collection.

![Login and Sign Up screen](screenshots/login-signup.png)

**Document Upload and Chat**

Users can select an LLM, upload source documents (PDF, DOCX, HTML — up to 200MB per file), and query them conversationally. The sidebar lists all uploaded documents with their IDs and lets users refresh the list or delete a document at any time.

![Chat interface with document upload and query in progress](screenshots/chat-query.png)

**Context-Aware Answers**

Responses are grounded in the selected uploaded document, with the model citing the source material and formatting structured answers — including code snippets — where relevant.

![Chat interface returning a context-aware answer](screenshots/chat-response.png)

---

## Features

* User registration and sign-in
* JWT-based authentication
* Protected API endpoints
* Selectable LLM model (e.g. `openai/gpt-oss-20b`) from the sidebar
* Document upload supporting PDF, DOCX, and HTML (up to 200MB per file)
* Uploaded document management — view, refresh, and delete documents by ID
* AI-powered question answering grounded in uploaded documents
* Retrieval-Augmented Generation (RAG)
* Conversation history awareness
* Context-aware document retrieval
* ChromaDB vector database integration
* Multiple session support
* Interactive Streamlit chat interface with live "generating response" state
* FastAPI backend with automatic API documentation

## Tech Stack

### Backend

* Python
* FastAPI
* LangChain
* LangChain Groq
* ChromaDB
* JWT Authentication
* Pydantic

### Frontend

* Streamlit
* Python
* Requests

### AI and RAG

* Large Language Model through Groq
* LangChain
* ChromaDB Vector Store
* History-Aware Retriever
* Conversational Retrieval Chain

## Project Structure

```text
rag-fastAPI/
│
├── backend/
│   ├── chroma_db/              # Local ChromaDB storage
│   ├── .env                    # Backend environment variables
│   ├── auth.py                 # Authentication logic
│   ├── chroma_utils.py         # ChromaDB utilities
│   ├── db_utils.py             # Database utilities
│   ├── langchain_utils.py      # LangChain and RAG logic
│   ├── main.py                 # FastAPI application entry point
│   ├── pydantic_models.py      # Pydantic request/response models
│   ├── requirements.txt
│   └── ...
│
├── frontend/
│   ├── .env                    # Frontend environment variables
│   ├── app_utils.py            # API communication utilities
│   ├── auth_ui.py              # Authentication interface
│   ├── chat_interface.py       # Chat interface
│   ├── sidebar.py              # Sidebar components (model select, upload, doc management)
│   ├── streamlit_app.py        # Streamlit application entry point
│   └── ...
│
├── screenshots/                # README screenshots
├── .gitignore
└── README.md
```

## How It Works

1. A user creates an account or signs in.
2. The frontend sends authentication requests to the FastAPI backend.
3. After successful authentication, the backend provides a JWT access token.
4. The user selects an LLM and uploads a document (PDF, DOCX, or HTML) via the sidebar.
5. The backend verifies the user's authentication token before processing the request.
6. The document is chunked, embedded, and stored in ChromaDB.
7. The user submits a question through the Streamlit chat interface.
8. Knowva retrieves relevant chunks from ChromaDB for the selected document.
9. The history-aware retriever considers prior conversation turns for context.
10. The retrieved context and user question are sent to the LLM via Groq.
11. The generated answer is returned to the frontend and displayed in the chat, with the response streamed in as it's generated.

## Installation

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd rag-fastAPI
```

### 2. Set Up the Backend

Create and activate a virtual environment:

```bash
cd backend

python -m venv venv
```

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file inside the `backend` directory:

```env
GROQ_API_KEY=your_groq_api_key
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

Add any additional environment variables required by your database configuration.

### 4. Start the FastAPI Backend

From the `backend` directory:

```bash
uvicorn main:app --reload
```

The API will typically be available at:

```text
http://127.0.0.1:8000
```

FastAPI's interactive API documentation is available at:

```text
http://127.0.0.1:8000/docs
```

## Frontend Setup

Open a new terminal and navigate to the frontend directory:

```bash
cd frontend
```

Create and activate a virtual environment if needed:

```bash
python -m venv venv
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file for frontend configuration:

```env
API_BASE_URL=http://127.0.0.1:8000
```

Update the variable name according to the configuration used in your application.

## Run the Streamlit Application

From the `frontend` directory:

```bash
streamlit run streamlit_app.py
```

The application will open in your browser. Log in or sign up, choose a model from the sidebar, upload a document, and start asking questions.

## Usage

1. **Sign up or log in** with a username and password.
2. **Select a model** from the "Select Model" dropdown in the sidebar (e.g. `openai/gpt-oss-20b`).
3. **Upload a document** — PDF, DOCX, or HTML, up to 200MB — using the Upload button.
4. **Review uploaded documents** in the sidebar; each is listed with its filename and document ID.
5. **Ask a question** in the query box referencing the uploaded content.
6. **Manage documents** — click "Refresh Document List" to update the list, or select a document ID and click "Delete Selected Document" to remove it.

## API Flow

```text
Streamlit Frontend
       │
       │ HTTP Requests
       ▼
FastAPI Backend
       │
       ├── JWT Authentication
       │
       ▼
LangChain RAG Pipeline
       │
       ├── History-Aware Retriever
       │
       ▼
ChromaDB Vector Store
       │
       ▼
Relevant Context
       │
       ▼
Groq LLM
       │
       ▼
AI Response
       │
       ▼
Streamlit Chat Interface
```

## Security

Sensitive information is stored in environment variables and should never be committed to the repository.

The included `.gitignore` excludes:

```text
.env
*.env
venv/
env/
.venv/
__pycache__/
chroma_db/
*.log
```

Before pushing the project to GitHub, verify that API keys, JWT secret keys, local databases, and log files are not being tracked.

## Future Improvements

* Cloud deployment for the backend and frontend
* Production database integration
* Password reset functionality
* User-specific knowledge bases
* Chat history persistence
* Role-based access control
* Improved retrieval and reranking
* Docker containerization

## License

This project is currently intended for educational and personal development purposes.

---

Built with FastAPI, Streamlit, LangChain, ChromaDB, and Groq.
