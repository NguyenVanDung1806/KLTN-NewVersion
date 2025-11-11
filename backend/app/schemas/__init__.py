# schemas/__init__.py
from .auth import (
    UserCreate,
    UserLogin,
    UserResponse,
    Token,
    TokenData
)
from .chat import (
    ConversationCreate,
    ConversationUpdate,
    ConversationResponse,
    MessageCreate,
    MessageResponse,
    ConversationWithMessages,
    ChatRequest,
    ChatResponse
)

__all__ = [
    "UserCreate",
    "UserLogin", 
    "UserResponse",
    "Token",
    "TokenData",
    "ConversationCreate",
    "ConversationUpdate",
    "ConversationResponse",
    "MessageCreate",
    "MessageResponse",
    "ConversationWithMessages",
    "ChatRequest",
    "ChatResponse"
]
