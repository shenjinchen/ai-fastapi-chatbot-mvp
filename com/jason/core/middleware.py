import time
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response
from com.jason.utils.log_utils import log as logger

# 配置日志

class RequestInterceptorMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # 记录请求开始时间
        start_time = time.time()

        # 记录请求信息
        logger.info(f"Incoming request: {request.method} {request.url}")
        logger.info(f"Headers: {dict(request.headers)}")

        # 处理请求
        response: Response = await call_next(request)

        # 计算请求处理时间
        process_time = time.time() - start_time
        # 记录响应信息
        logger.info(f"Response status: {response.status_code}")
        logger.info(f"Process time: {process_time:.4f} seconds")

        return response

class ErrorHandlingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        try:
            return await call_next(request)
        except Exception as e:
            logger.error(f"Exception occurred: {str(e)}")
            return Response(
                content=f"Internal server error: {str(e)}",
                status_code=500,
                media_type="text/plain"
            )