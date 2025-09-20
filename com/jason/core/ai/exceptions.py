from fastapi import HTTPException, status

class AIException(HTTPException):
    """AI 服务相关的基础异常类"""
    
    def __init__(self,
                 detail: str = "AI 服务错误",
                 status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR):
        super().__init__(status_code=status_code, detail=detail)

class OpenAIKeyNotFound(AIException):
    """OpenAI API Key 未找到异常"""
    
    def __init__(self):
        super().__init__(
            detail="未找到 OpenAI API Key，请确保已设置 OPENAI_API_KEY 环境变量",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

class ModelTimeout(AIException):
    """模型请求超时异常"""
    
    def __init__(self):
        super().__init__(
            detail="AI 模型响应超时，请稍后重试",
            status_code=status.HTTP_504_GATEWAY_TIMEOUT
        )

class ModelError(AIException):
    """模型调用错误异常"""
    
    def __init__(self, detail: str = "AI 模型调用错误"):
        super().__init__(
            detail=detail,
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

class InvalidPrompt(AIException):
    """无效的提示文本异常"""
    
    def __init__(self):
        super().__init__(
            detail="无效的提示文本，请检查输入内容",
            status_code=status.HTTP_400_BAD_REQUEST
        )

class RateLimitExceeded(AIException):
    """API 调用频率限制异常"""
    
    def __init__(self):
        super().__init__(
            detail="API 调用频率限制已超过，请稍后重试",
            status_code=status.HTTP_429_TOO_MANY_REQUESTS
        )