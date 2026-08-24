from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime


class LoginRequest(BaseModel):
    username: str
    password: str

class SignupRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str


class ModelName(str, Enum):
    OPENAI = "openai/gpt-oss-20b"


class QueryInput(BaseModel):
    question: str
    session_id: str = Field(default=None)
    model: ModelName = Field(default=ModelName.OPENAI)


class QueryResponse(BaseModel):
    answer: str
    session_id: str
    model : ModelName

class DocumentInfo(BaseModel):
    id : int
    filename: str
    upload_timestamp: datetime

class DeleteFileRequest(BaseModel):
    file_id: int
    