"""
Chatbot API Router
Handles AI chatbot interactions using Google Gemini
"""
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
import google.generativeai as genai
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database import get_db
from models.user import User
from models.conversation import Conversation
from models.chat_history import ChatHistory, MessageRole
from core.auth import get_optional_user
from schemas.chat import ChatRequest, ChatResponse

router = APIRouter()

# Configure Gemini AI
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY and GEMINI_API_KEY != "your-gemini-api-key-here":
    genai.configure(api_key=GEMINI_API_KEY)
    print("✅ Gemini AI configured for chatbot")
else:
    print("⚠️  GEMINI_API_KEY not configured")


@router.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    current_user: User = Depends(get_optional_user),
    db: Session = Depends(get_db)
):
    """
    AI chatbot endpoint for agricultural questions
    
    Args:
        request: ChatRequest with question field
    
    Returns:
        ChatResponse with AI answer
    """
    if not GEMINI_API_KEY or GEMINI_API_KEY == "your-gemini-api-key-here":
        raise HTTPException(
            status_code=503,
            detail="Chatbot service not configured. GEMINI_API_KEY missing."
        )
    
    try:
        # System context for agricultural chatbot
        system_context = """
Bạn là trợ lý AI chuyên về nông nghiệp Việt Nam, đặc biệt về:
- Bệnh cây trồng (lúa, cà chua, táo, dâu tây, khoai tây, v.v.)
- Phương pháp điều trị và phòng ngừa
- Kỹ thuật canh tác
- Bón phân, tưới nước
- Sâu bệnh và cách xử lý

HƯỚNG DẪN TRẢ LỜI:
- Trả lời NGẮN GỌN (3-5 câu), dễ hiểu
- THỰC TẾ với điều kiện Việt Nam
- Đưa tên thuốc thương mại ở VN nếu cần
- Dùng emoji để thân thiện (🌱 💊 🛡️ 🌾)
- Nếu không chắc chắn, khuyên hỏi chuyên gia
- Trả lời bằng tiếng Việt
- Sử dụng <br><br> để xuống dòng giữa các đoạn

Ví dụ câu trả lời tốt:
"🌾 Bệnh đạo ôn lúa thường xuất hiện khi:<br><br>• Nhiệt độ 25-28°C, độ ẩm cao<br>• Bón đạm quá nhiều<br>• Mưa kéo dài<br><br>💊 Phòng trừ: Phun Tricyclazole 75WP (0.6-0.8g/lít) khi thấy triệu chứng đầu tiên."
"""
        
        model = genai.GenerativeModel('models/gemini-2.5-flash')
        response = model.generate_content(f"{system_context}\n\nCâu hỏi: {request.question}")
        ai_answer = response.text
        
        # Save to database if user is logged in
        conversation_id = request.conversation_id
        message_id = None
        
        if current_user:
            # Create or get conversation
            if not conversation_id:
                # Auto-generate title from question (first 50 chars)
                title = request.conversation_title or request.question[:50]
                if len(request.question) > 50:
                    title += "..."
                
                new_conversation = Conversation(
                    user_id=current_user.id,
                    title=title,
                    description="AI Chat"
                )
                db.add(new_conversation)
                db.commit()
                db.refresh(new_conversation)
                conversation_id = new_conversation.id
            else:
                # Verify conversation belongs to user
                conversation = db.query(Conversation).filter(
                    Conversation.id == conversation_id,
                    Conversation.user_id == current_user.id
                ).first()
                
                if not conversation:
                    raise HTTPException(status_code=404, detail="Conversation not found")
            
            # Save user message
            user_message = ChatHistory(
                conversation_id=conversation_id,
                role=MessageRole.USER,
                content=request.question
            )
            db.add(user_message)
            
            # Save assistant response
            assistant_message = ChatHistory(
                conversation_id=conversation_id,
                role=MessageRole.ASSISTANT,
                content=ai_answer
            )
            db.add(assistant_message)
            db.commit()
            db.refresh(assistant_message)
            
            message_id = assistant_message.id
        
        # Return response with conversation_id if available
        if conversation_id:
            return ChatResponse(
                response=ai_answer,
                conversation_id=conversation_id,
                message_id=message_id or 0
            )
        else:
            # Guest user (no conversation saved)
            return ChatResponse(
                response=ai_answer,
                conversation_id=0,
                message_id=0
            )
    
    except Exception as e:
        print(f"Chatbot API Error: {e}")
        raise HTTPException(
            status_code=500,
            detail="Error processing chatbot request"
        )

@router.get("/chat/suggestions")
async def get_suggestions():
    """
    Get suggested questions for chatbot
    
    Returns:
        List of suggested questions
    """
    suggestions = [
        "Cách phòng ngừa bệnh đạo ôn lúa?",
        "Triệu chứng bệnh héo vàng cà chua?",
        "Khi nào nên bón phân cho lúa?",
        "Làm sao biết cây bị thiếu đạm?",
        "Thuốc trừ sâu nào an toàn cho cà chua?",
        "Cách xử lý bệnh thán thư trên cây ăn trái?",
        "Phòng bệnh phấn trắng cho dưa leo?",
        "Tưới nước như thế nào cho lúa?"
    ]
    return {"suggestions": suggestions}
