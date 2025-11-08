from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime


# --------------------
# User Schemas
# --------------------
class UserBase(BaseModel):
    email: EmailStr
    full_name: str


class UserCreate(UserBase):
    password: str


class UserResponse(UserBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class UserLogin(BaseModel):
    email: EmailStr
    password: str


# --------------------
# Token Schemas
# --------------------
class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: Optional[str] = None


# --------------------
# Message Schemas
# --------------------
class MessageBase(BaseModel):
    role: str
    content: str


class MessageCreate(MessageBase):
    chat_id: int


class MessageResponse(MessageBase):
    id: int
    chat_id: int
    created_at: datetime

    class Config:
        from_attributes = True


# --------------------
# Chat Schemas
# --------------------
class ChatBase(BaseModel):
    title: str


class ChatCreate(ChatBase):
    title: Optional[str] = "New Chat"


class ChatResponse(ChatBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime
    messages: List[MessageResponse] = []

    class Config:
        from_attributes = True


class ChatListResponse(BaseModel):
    id: int
    title: str
    created_at: datetime
    updated_at: datetime
    message_count: int

    class Config:
        from_attributes = True


# --------------------
# Chat Request/Response for Agent Interaction
# --------------------
class ChatRequest(BaseModel):
    message: str
    chat_id: Optional[int] = None


class ChatAgentResponse(BaseModel):
    chat_id: int
    user_message: MessageResponse
    agent_message: MessageResponse
