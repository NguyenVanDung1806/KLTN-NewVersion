# api/conversations.py
"""
API endpoints for conversation management
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import get_db
from models.user import User
from models.conversation import Conversation
from models.chat_history import ChatHistory
from schemas.chat import (
    ConversationCreate,
    ConversationUpdate,
    ConversationResponse,
    ConversationWithMessages,
    MessageResponse
)
from core.auth import get_current_user

router = APIRouter()


@router.post("/conversations", response_model=ConversationResponse, status_code=status.HTTP_201_CREATED)
async def create_conversation(
    conversation_data: ConversationCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Create a new conversation for the current user
    
    Args:
        conversation_data: Conversation title and description
        current_user: Current authenticated user
        db: Database session
    
    Returns:
        Created conversation
    """
    new_conversation = Conversation(
        user_id=current_user.id,
        title=conversation_data.title,
        description=conversation_data.description
    )
    
    db.add(new_conversation)
    db.commit()
    db.refresh(new_conversation)
    
    # Add message count
    response = ConversationResponse.from_orm(new_conversation)
    response.message_count = 0
    
    return response


@router.get("/conversations", response_model=List[ConversationResponse])
async def list_conversations(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
    limit: int = 50,
    offset: int = 0
):
    """
    Get all conversations for the current user
    
    Args:
        current_user: Current authenticated user
        db: Database session
        limit: Maximum number of conversations to return
        offset: Number of conversations to skip
    
    Returns:
        List of user's conversations with message counts
    """
    # Get conversations with message counts
    conversations = db.query(
        Conversation,
        func.count(ChatHistory.id).label('message_count')
    ).outerjoin(
        ChatHistory, Conversation.id == ChatHistory.conversation_id
    ).filter(
        Conversation.user_id == current_user.id
    ).group_by(
        Conversation.id
    ).order_by(
        Conversation.updated_at.desc()
    ).limit(limit).offset(offset).all()
    
    # Build response with message counts
    result = []
    for conv, msg_count in conversations:
        conv_response = ConversationResponse.from_orm(conv)
        conv_response.message_count = msg_count
        result.append(conv_response)
    
    return result


@router.get("/conversations/{conversation_id}", response_model=ConversationWithMessages)
async def get_conversation(
    conversation_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get a specific conversation with all messages
    
    Args:
        conversation_id: Conversation ID
        current_user: Current authenticated user
        db: Database session
    
    Returns:
        Conversation with all messages
    
    Raises:
        HTTPException: If conversation not found or not owned by user
    """
    # Get conversation
    conversation = db.query(Conversation).filter(
        Conversation.id == conversation_id,
        Conversation.user_id == current_user.id
    ).first()
    
    if not conversation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found"
        )
    
    # Get all messages
    messages = db.query(ChatHistory).filter(
        ChatHistory.conversation_id == conversation_id
    ).order_by(ChatHistory.created_at.asc()).all()
    
    # Build response
    conv_response = ConversationResponse.from_orm(conversation)
    conv_response.message_count = len(messages)
    
    return ConversationWithMessages(
        conversation=conv_response,
        messages=[MessageResponse.from_orm(msg) for msg in messages]
    )


@router.put("/conversations/{conversation_id}", response_model=ConversationResponse)
async def update_conversation(
    conversation_id: int,
    conversation_data: ConversationUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Update a conversation's title or description
    
    Args:
        conversation_id: Conversation ID
        conversation_data: Updated data
        current_user: Current authenticated user
        db: Database session
    
    Returns:
        Updated conversation
    
    Raises:
        HTTPException: If conversation not found or not owned by user
    """
    # Get conversation
    conversation = db.query(Conversation).filter(
        Conversation.id == conversation_id,
        Conversation.user_id == current_user.id
    ).first()
    
    if not conversation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found"
        )
    
    # Update fields
    if conversation_data.title is not None:
        conversation.title = conversation_data.title
    if conversation_data.description is not None:
        conversation.description = conversation_data.description
    
    db.commit()
    db.refresh(conversation)
    
    # Get message count
    message_count = db.query(func.count(ChatHistory.id)).filter(
        ChatHistory.conversation_id == conversation_id
    ).scalar()
    
    response = ConversationResponse.from_orm(conversation)
    response.message_count = message_count
    
    return response


@router.delete("/conversations/{conversation_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_conversation(
    conversation_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Delete a conversation and all its messages
    
    Args:
        conversation_id: Conversation ID
        current_user: Current authenticated user
        db: Database session
    
    Raises:
        HTTPException: If conversation not found or not owned by user
    """
    # Get conversation
    conversation = db.query(Conversation).filter(
        Conversation.id == conversation_id,
        Conversation.user_id == current_user.id
    ).first()
    
    if not conversation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found"
        )
    
    # Delete conversation (messages will be deleted via cascade)
    db.delete(conversation)
    db.commit()
    
    return None
