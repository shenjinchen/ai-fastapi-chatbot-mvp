import os
from typing import Optional
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

class AISettings(BaseSettings):
    """AI 服务相关的配置"""
    
    # OpenAI 配置
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    OPENAI_API_MODEL: str = os.getenv("OPENAI_API_MODEL")
    OPENAI_API_BASE: str = os.getenv("OPENAI_API_BASE")
    OPENAI_DEFAULT_TEMPERATURE: float = 0.7
    OPENAI_DEFAULT_MAX_TOKENS: int = 1000
    
    # 超时设置
    OPENAI_TIMEOUT: int = 30  # 秒
    
    # 重试设置
    OPENAI_MAX_RETRIES: int = 3
    OPENAI_RETRY_DELAY: float = 1.0  # 秒

# 创建全局配置实例
ai_settings = AISettings()