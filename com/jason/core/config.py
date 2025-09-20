import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 应用配置
class Settings:
    API_V1_STR: str = "/api"
    SECRET_KEY: str = os.getenv("SECRET_KEY", "secret-key")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:////Users/shenjinchen/traeProjects/ai-services/fastapi-chatbot-mvp/data/sql_app.db")

common_config = Settings()
