from typing import Dict, List
import spacy
import numpy as np
from collections import Counter
from datetime import datetime

class ProfileManager:
    def __init__(self):
        self.nlp = spacy.load("zh_core_web_sm")
        self.decay_rate = 0.8
        
    async def get_profile(self, user_id: str) -> Dict:
        # TODO: 从Neo4j获取用户画像
        # 这里先返回模拟数据
        return {
            "preferences": ["科技", "音乐"],
            "avoid_topics": ["政治"],
            "communication_style": "casual",
            "active_hours": "20:00-23:00",
            "vocab_patterns": {
                "高频表情": ["😊", "👍"],
                "常用句式": ["我觉得", "是不是"]
            }
        }
    
    async def update_profile(
        self, 
        user_id: str, 
        recent_conversations: List[Dict]
    ) -> Dict:
        # 提取新的特征
        new_features = self._extract_features(recent_conversations)
        
        # 获取现有画像
        current_profile = await self.get_profile(user_id)
        
        # 应用衰减更新
        updated_profile = self._apply_decay_update(current_profile, new_features)
        
        # TODO: 保存到Neo4j
        return updated_profile
    
    def _extract_features(self, conversations: List[Dict]) -> Dict:
        features = {
            "preferences": [],
            "vocab_patterns": {
                "高频词": [],
                "表情": [],
                "句式": []
            },
            "sentiment": 0.0,
            "formality": 0.0
        }
        
        # 只分析用户消息
        user_messages = [msg["content"] for msg in conversations if msg["role"] == "user"]
        
        for message in user_messages:
            doc = self.nlp(message)
            
            # 提取关键词
            keywords = [token.text for token in doc if not token.is_stop and token.is_alpha]
            features["vocab_patterns"]["高频词"].extend(keywords)
            
            # 提取表情符号
            emojis = [char for char in message if self._is_emoji(char)]
            features["vocab_patterns"]["表情"].extend(emojis)
            
            # 分析句式
            features["vocab_patterns"]["句式"].extend(self._extract_patterns(doc))
        
        # 统计处理
        for key in features["vocab_patterns"]:
            counter = Counter(features["vocab_patterns"][key])
            features["vocab_patterns"][key] = dict(counter.most_common(5))
        
        return features
    
    def _apply_decay_update(self, old_profile: Dict, new_features: Dict) -> Dict:
        updated = old_profile.copy()
        
        # 更新词汇模式
        for pattern_type, new_patterns in new_features["vocab_patterns"].items():
            old_patterns = updated.get("vocab_patterns", {}).get(pattern_type, {})
            updated["vocab_patterns"][pattern_type] = {
                word: self.decay_rate * old_patterns.get(word, 0) + 
                      (1 - self.decay_rate) * new_patterns.get(word, 0)
                for word in set(old_patterns) | set(new_patterns)
            }
        
        return updated
    
    def _is_emoji(self, char: str) -> bool:
        # 简单的emoji检测
        return len(char) == 1 and ord(char) > 126980
    
    def _extract_patterns(self, doc) -> List[str]:
        # 提取常见句式模式
        patterns = []
        for sent in doc.sents:
            if "吗" in sent.text:
                patterns.append("疑问句")
            if "！" in sent.text:
                patterns.append("感叹句")
        return patterns 