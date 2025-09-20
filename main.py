from com.jason.core.database import Base, engine
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from com.jason.api.routes import router as api_router
from com.jason.core.database import create_tables

# 创建FastAPI应用实例
from com.jason.core.middleware import RequestInterceptorMiddleware, ErrorHandlingMiddleware

from fastapi import FastAPI
from com.jason.api.routes import router as api_router

# app = FastAPI()


app = FastAPI(
    title="FastAPI Auth Service",
    description="基于FastAPI的认证服务",
    version="1.0.0",
    swagger_ui_parameters={
        "swagger_js_url": "https://cdn.jsdelivr.net/npm/swagger-ui-dist@3/swagger-ui-bundle.js",
        "swagger_css_url": "https://cdn.jsdelivr.net/npm/swagger-ui-dist@3/swagger-ui.css"
    }
)

@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI Auth Service"}

app.include_router(api_router, prefix="/api")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 添加请求拦截器中间件
app.add_middleware(RequestInterceptorMiddleware)
app.add_middleware(ErrorHandlingMiddleware)

# 在应用启动时创建数据库表
@app.on_event("startup")
def on_startup():
    create_tables()

# 包含API路由
app.include_router(api_router)

# 健康检查端点
@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI Auth Service"}

if __name__ == "__main__":
    try:
        uvicorn.run(app, host="0.0.0.0", port=8000)
    except ImportError:
        print("未能导入 uvicorn 包，请确保已安装该包。")
