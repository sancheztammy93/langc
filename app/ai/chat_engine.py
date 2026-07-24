from typing import Dict, List, Optional
import json
from sentence_transformers import SentenceTransformer
from .profile_manager import ProfileManager
from .ollama_client import OllamaClient
from ..core.config import settings

class ChatEngine:
    def __init__(self):
        self.profile_manager = ProfileManager()
        self.embedding_model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
        self.ollama_client = OllamaClient()
        
    async def generate_response(
        self, 
        user_id: str, 
        message: str, 
        conversation_history: List[Dict] = None
    ) -> str:
        # 获取用户画像
        user_profile = await self.profile_manager.get_profile(user_id)
        
        # 构建提示词
        prompt = self._build_prompt(message, user_profile, conversation_history)
        
        # 调用Ollama生成回复
        if settings.CHAT_MODEL_TYPE == "ollama":
            if conversation_history:
                # 使用聊天历史构建消息列表
                messages = []
                for msg in conversation_history[-5:]:  # 只使用最近5条记录
                    messages.append({
                        "role": msg["role"],
                        "content": msg["content"]
                    })
                messages.append({
                    "role": "user",
                    "content": message
                })
                response = await self.ollama_client.chat(messages)
            else:
                # 如果没有历史记录，直接使用generate接口
                response = await self.ollama_client.generate(
                    prompt=message,
                    system_prompt=self._build_system_prompt(user_profile)
                )
        else:
            # 其他模型的处理逻辑
            response = f"基于您的偏好[{', '.join(user_profile.get('preferences', []))}]，我的回答是..."
        
        # 更新对话历史
        if conversation_history is None:
            conversation_history = []
        conversation_history.append({
            "role": "user",
            "content": message
        })
        conversation_history.append({
            "role": "assistant",
            "content": response
        })
        
        # 定期触发画像更新
        if len(conversation_history) % 5 == 0:
            await self.profile_manager.update_profile(user_id, conversation_history[-10:])
        
        return response
    
    def _build_system_prompt(self, user_profile: Dict) -> str:
        return f"""你是一个智能AI助手，需要根据用户画像来调整回复风格。

用户画像信息：
- 偏好：{', '.join(user_profile.get('preferences', []))}
- 敏感话题：{', '.join(user_profile.get('avoid_topics', []))}
- 交互风格：{user_profile.get('communication_style', '正常')}

请注意：
1. 避免讨论用户的敏感话题
2. 使用用户偏好的交互风格
3. 回答要准确、有帮助且符合用户的兴趣领域"""
    
    def _build_prompt(
        self, 
        message: str, 
        user_profile: Dict, 
        conversation_history: Optional[List[Dict]]
    ) -> str:
        prompt_template = f"""
        [用户画像]
        偏好：{', '.join(user_profile.get('preferences', []))}
        敏感话题：{', '.join(user_profile.get('avoid_topics', []))}
        交互风格：{user_profile.get('communication_style', '正常')}
        
        [历史对话]
        {self._format_history(conversation_history) if conversation_history else '无'}
        
        [当前输入]
        用户：{message}
        AI：
        """
        return prompt_template
    
    def _format_history(self, history: List[Dict]) -> str:
        formatted = []
        for msg in history[-5:]:  # 只保留最近5条对话
            role = "用户" if msg["role"] == "user" else "AI"
            formatted.append(f"{role}：{msg['content']}")
        return "\n".join(formatted) 