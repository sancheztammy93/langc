from fastapi import APIRouter, Depends, HTTPException
from typing import List, Dict
from pydantic import BaseModel
from ..ai.chat_engine import ChatEngine
from ..core.security import get_current_user

router = APIRouter()
chat_engine = ChatEngine()

class MessageRequest(BaseModel):
    content: str
    conversation_id: str = None

class MessageResponse(BaseModel):
    content: str
    conversation_id: str

@router.post("/send", response_model=MessageResponse)
async def send_message(
    message: MessageRequest,
    current_user: str = Depends(get_current_user)
):
    try:
        response = await chat_engine.generate_response(
            user_id=current_user,
            message=message.content
        )
        
        return MessageResponse(
            content=response,
            conversation_id=message.conversation_id or "new_conversation"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e)) 