import os
from typing import Optional, Dict, Any
# from langchain.chat_models import ChatOpenAI
# from langchain_community.chat_models import ChatOpenAI
from langchain_openai.chat_models import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage, AIMessage
from com.jason.core.ai.config import AISettings
from com.jason.core.ai.exceptions import OpenAIKeyNotFound, ModelError, ModelTimeout, RateLimitExceeded


class LLMService:
    """LangChain 大语言模型服务类，用于调用各种模型"""
    
    def __init__(self,
                 temperature: float = None,
                 max_tokens: int = None):
        """
        初始化 LLM 服务
        
        Args:
            model_name: 使用的模型名称，默认为配置中的 OPENAI_API_MODEL
            temperature: 生成文本的随机性，范围 0-2 之间，值越高越随机，默认为配置中的 OPENAI_DEFAULT_TEMPERATURE
            max_tokens: 生成文本的最大令牌数，默认为配置中的 OPENAI_DEFAULT_MAX_TOKENS
        """
        # 使用配置中的值或默认值
        ai_settings = AISettings()
        self.api_key = ai_settings.OPENAI_API_KEY
        self.api_base = ai_settings.OPENAI_API_BASE
        self.model_name = ai_settings.OPENAI_API_MODEL
        if not self.api_key:
            raise OpenAIKeyNotFound()
            
        # 创建 ChatOpenAI 实例
        self.chat_model = ChatOpenAI(
            openai_api_key=self.api_key,
            model_name=self.model_name,
            openai_api_base=self.api_base,
            temperature=temperature if temperature is not None else ai_settings.OPENAI_DEFAULT_TEMPERATURE,
            max_tokens=max_tokens if max_tokens is not None else ai_settings.OPENAI_DEFAULT_MAX_TOKENS,
            timeout=ai_settings.OPENAI_TIMEOUT
        )
    

# 创建全局单例实例
_llm_service_instance = None

def get_llm_model() -> LLMService:
    """获取 LLM 服务的单例实例"""
    global _llm_service_instance
    if _llm_service_instance is None:
        _llm_service_instance = LLMService()
    return _llm_service_instance.chat_model