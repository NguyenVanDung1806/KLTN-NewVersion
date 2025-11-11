# schemas/chat.py
"""
Pydantic schemas for chat history and conversations
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class ConversationCreate(BaseModel):
    """Schema for creating a new conversation"""
    title: str = Field(..., max_length=200)
    description: Optional[str] = Field(None, max_length=500)


class ConversationUpdate(BaseModel):
    """Schema for updating a conversation"""
    title: Optional[str] = Field(None, max_length=200)
    description: Optional[str] = Field(None, max_length=500)


class ConversationResponse(BaseModel):
    """Schema for conversation response"""
    id: int
    user_id: int
    title: str
    description: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    message_count: int = 0  # Number of messages in conversation
    
    class Config:
        from_attributes = True


class MessageCreate(BaseModel):
    """Schema for creating a chat message"""
    conversation_id: int
    role: str = Field(..., pattern="^(user|assistant|system)$")
    content: str = Field(..., min_length=1)
    metadata: Optional[str] = None


class MessageResponse(BaseModel):
    """Schema for chat message response"""
    id: int
    conversation_id: int
    role: str
    content: str
    message_metadata: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True


class ConversationWithMessages(BaseModel):
    """Schema for conversation with all messages"""
    conversation: ConversationResponse
    messages: List[MessageResponse]


class ChatRequest(BaseModel):
    """Schema for chat request (with optional conversation_id)"""
    question: str = Field(..., min_length=1)
    conversation_id: Optional[int] = None
    conversation_title: Optional[str] = None


class ChatResponse(BaseModel):
    """Schema for chat response (includes conversation_id)"""
    response: str
    conversation_id: int
    message_id: int
