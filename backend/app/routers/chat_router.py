from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List

from app.database import get_db
from app.models import User, Chat, Message
from app.schemas import (
    ChatCreate,
    ChatResponse,
    ChatListResponse,
    ChatRequest,
    ChatAgentResponse,
    MessageResponse,
)
from app.auth import get_current_user
from app.crew_agent import sales_agent_service

router = APIRouter(prefix="/api/chats", tags=["chats"])


@router.post("/", response_model=ChatResponse, status_code=status.HTTP_201_CREATED)
def create_chat(
    chat: ChatCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Create a new chat session"""
    new_chat = Chat(user_id=current_user.id, title=chat.title)
    db.add(new_chat)
    db.commit()
    db.refresh(new_chat)

    # Add initial greeting message from agent
    greeting = sales_agent_service.initialize_conversation()
    initial_message = Message(
        chat_id=new_chat.id,
        role="agent",
        content=greeting,
    )
    db.add(initial_message)
    db.commit()
    db.refresh(initial_message)

    return new_chat


@router.get("/", response_model=List[ChatListResponse])
def get_user_chats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get all chats for the current user"""
    chats = (
        db.query(Chat, func.count(Message.id).label("message_count"))
        .outerjoin(Message)
        .filter(Chat.user_id == current_user.id)
        .group_by(Chat.id)
        .order_by(Chat.updated_at.desc())
        .all()
    )

    result = []
    for chat, msg_count in chats:
        result.append({
            "id": chat.id,
            "title": chat.title,
            "created_at": chat.created_at,
            "updated_at": chat.updated_at,
            "message_count": msg_count,
        })
    return result


@router.get("/{chat_id}", response_model=ChatResponse)
def get_chat(
    chat_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get a specific chat with all messages"""
    chat = (
        db.query(Chat)
        .filter(Chat.id == chat_id, Chat.user_id == current_user.id)
        .first()
    )
    if not chat:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Chat not found",
        )
    return chat


@router.post("/message", response_model=ChatAgentResponse)
def send_message(
    chat_request: ChatRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Send a message and get agent response"""

    # If no chat_id, create new chat
    if not chat_request.chat_id:
        title = (
            chat_request.message[:50] + "..."
            if len(chat_request.message) > 50
            else chat_request.message
        )
        new_chat = Chat(user_id=current_user.id, title=title)
        db.add(new_chat)
        db.commit()
        db.refresh(new_chat)
        chat_id = new_chat.id
    else:
        chat = (
            db.query(Chat)
            .filter(
                Chat.id == chat_request.chat_id,
                Chat.user_id == current_user.id,
            )
            .first()
        )
        if not chat:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Chat not found",
            )
        chat_id = chat_request.chat_id

    # Save user message
    user_message = Message(
        chat_id=chat_id,
        role="user",
        content=chat_request.message,
    )
    db.add(user_message)
    db.commit()
    db.refresh(user_message)

    # Get chat history for context
    previous_messages = (
        db.query(Message)
        .filter(Message.chat_id == chat_id)
        .order_by(Message.created_at)
        .all()
    )
    chat_history = [
        {"role": msg.role, "content": msg.content}
        for msg in previous_messages[:-1]  # exclude latest user message
    ]

    # Get agent response
    agent_response_text = sales_agent_service.get_agent_response(
        chat_request.message, chat_history
    )

    # Save agent message
    agent_message = Message(
        chat_id=chat_id,
        role="agent",
        content=agent_response_text,
    )
    db.add(agent_message)
    db.commit()
    db.refresh(agent_message)

    # Update chat timestamp
    chat = db.query(Chat).filter(Chat.id == chat_id).first()
    db.commit()

    return {
        "chat_id": chat_id,
        "user_message": user_message,
        "agent_message": agent_message,
    }


@router.delete("/{chat_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_chat(
    chat_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Delete a chat"""
    chat = (
        db.query(Chat)
        .filter(Chat.id == chat_id, Chat.user_id == current_user.id)
        .first()
    )
    if not chat:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Chat not found",
        )
    db.delete(chat)
    db.commit()
    return None
