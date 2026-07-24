from fastapi import APIRouter, Depends, HTTPException
from typing import Dict
from ..ai.profile_manager import ProfileManager
from ..core.security import get_current_user

router = APIRouter()
profile_manager = ProfileManager()

@router.get("/me")
async def get_my_profile(current_user: str = Depends(get_current_user)) -> Dict:
    try:
        return await profile_manager.get_profile(current_user)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/update")
async def force_update_profile(current_user: str = Depends(get_current_user)) -> Dict:
    try:
        # 这里可以添加强制更新画像的逻辑
        return {"message": "Profile update triggered"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e)) 