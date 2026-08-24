from fastapi import FastAPI, File, UploadFile,Depends, HTTPException, status
from pydantic_models import LoginRequest,TokenResponse,SignupRequest,QueryInput, QueryResponse, DocumentInfo, DeleteFileRequest
from langchain_utils import get_rag_chain
from db_utils import insert_application_logs, get_chat_history, get_all_documents, insert_document_record, delete_document_record
from chroma_utils import index_document_to_chroma, delete_doc_from_chroma
from auth import create_access_token, get_current_user, verify_password, hash_password

import os
import uuid
import logging
import shutil

#set up logging
logging.basicConfig(filename= 'app.log', level=logging.INFO)

#Initialize FastAPI app
app = FastAPI()

users_db ={}

@app.post("/signup")
async def signup(user: SignupRequest):

    username = user.username.strip().lower()

    if username in users_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already exists"
        )

    users_db[username] = {
        "username": username,
        "hashed_password": hash_password(user.password)
    }

    return {
        "message": "Account created successfully"
    }


#login endpoint
@app.post("/login", response_model=TokenResponse)
async def login(login_data: LoginRequest):

    username = login_data.username.strip().lower()

    user = users_db.get(username)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )

    if not verify_password(
        login_data.password,
        user["hashed_password"]
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )

    access_token = create_access_token(
        data={"sub": username}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


#chat endpoint

@app.post("/chat", response_model = QueryResponse)
async def chat(
    query_input : QueryInput,
    current_user: str = Depends(get_current_user)
    ):
    session_id= query_input.session_id or str(uuid.uuid4())
    logging.info(f"session ID: {session_id}, User Query: {query_input.question}, Model: {query_input.model.value}")

    chat_history = get_chat_history(session_id)
    rag_chain = get_rag_chain(query_input.model.value)
    answer = rag_chain.invoke({
        "input": query_input.question,
        "chat_history": chat_history
    })['answer']

    insert_application_logs(session_id, query_input.question, answer, query_input.model.value)
    logging.info(f"Session ID: {session_id}, AI Response: {answer}")
    return QueryResponse(answer = answer, session_id = session_id, model= query_input.model)


#document upload

@app.post("/upload-doc")
async def upload_and_index_document(file: UploadFile = File(...)):
    allowed_extension = ['.pdf', '.docx' , '.html']
    file_extension = os.path.splitext(file.filename)[1].lower()

    if file_extension not in allowed_extension:
        raise HTTPException(status_code=400, detail= f"Unsupported file type. Allowed types are: {','.join(allowed_extension)}")

    temp_file_path = f"temp_{file.filename}"

    try:
        #save the uploaded file in a temp file
        with open(temp_file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        file_id= insert_document_record(file.filename)
        success = index_document_to_chroma(temp_file_path, file_id)

        if success:
            return {"message" : f"File {file.filename} has been sucessfully uploaded and indexed.", "file_id": file_id}
        else:
            delete_document_record(file_id)
            raise HTTPException(status_code=500, detail=f"Failed to index {file.filename}")
    finally:
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)


#List Document

@app.get("/list-docs", response_model = list[DocumentInfo])
def list_documents():
    return get_all_documents()



#Delete Document 

@app.post("/delete-doc")
async def delete_document(request: DeleteFileRequest):
    chroma_delete_success = delete_doc_from_chroma(request.file_id)

    if chroma_delete_success:
        db_delete_success = delete_document_record(request.file_id)
        if db_delete_success:
            return {"message" : f"Successfully deleted document with file_id {request.file_id} from the system."}
        else:
            return {"error" : f"Deleted from Chroma but failed to delete document with file_id {request.file_id} from the system."}
    else:
        return {"error" : f"Failed to delete document with file_id {request.file_id} from Chroma."}
