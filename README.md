# FastAPI Auth Service

一个基于FastAPI的认证服务，包含登录接口和统一权限认证功能。

## 功能特点
- 基于JWT的身份验证系统
- 登录接口支持用户名/密码验证
- 统一的权限认证中间件
- 模拟用户数据库（可替换为实际数据库）

## 安装步骤

1. 克隆项目
```bash
cd ./fastapi-auth-mvp
```

2. 创建虚拟环境
```bash
python -m venv venv
# 激活虚拟环境
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

3. 安装依赖
```bash
pip install -r requirements.txt
```

4. 配置环境变量
编辑.env文件，替换默认密钥为安全的随机值：
```
SECRET_KEY=your-secure-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## 运行服务
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## API文档
服务启动后，可通过以下地址访问自动生成的API文档：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 接口说明

### 登录接口
- URL: `/token`
- 方法: POST
- 参数: form-data形式的username和password
- 返回: 包含access_token和token_type的JSON

### 受保护接口示例
- `/users/me/`: 获取当前用户信息
- `/users/me/items/`: 获取当前用户的项目列表

所有受保护接口需要在请求头中包含：
```
Authorization: Bearer {access_token}
```

## 自定义用户数据库
要使用实际数据库，可修改以下函数：
- `get_user`: 从数据库获取用户信息
- `authenticate_user`: 验证用户凭据

## 依赖包说明
- fastapi: Web框架
- uvicorn: ASGI服务器
- passlib: 密码哈希
- python-jose: JWT生成和验证
- pydantic: 数据验证
- python-dotenv: 环境变量管理