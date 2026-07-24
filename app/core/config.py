from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # 基础配置
    PROJECT_NAME: str = "双AI协作系统"
    API_V1_STR: str = "/api"
    
    # 数据库配置
    TIMESCALEDB_URL: str = "postgresql://user:password@localhost:5432/chat_history"
    NEO4J_URL: str = "bolt://localhost:7687"
    NEO4J_USER: str = "neo4j"
    NEO4J_PASSWORD: str = "password"
    
    # AI模型配置
    CHAT_MODEL_TYPE: str = "ollama"  # 可选: "ollama", "gpt-4", "claude-3"
    CHAT_MODEL: str = "llama2"  # Ollama模型名称
    OLLAMA_BASE_URL: str = "http://localhost:6399"
    SUMMARY_MODEL: str = "facebook/bart-large-cnn"
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    
    # 安全配置
    SECRET_KEY: str = "your-secret-key"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    class Config:
        case_sensitive = True
        env_file = ".env"

settings = Settings() 