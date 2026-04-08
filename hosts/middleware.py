import time
import logging

logger = logging.getLogger(__name__)

class RequestTimingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()
        response = self.get_response(request)
        duration = time.time() - start_time
        logger.info(f"{request.method} {request.path} 耗时: {duration:.3f}秒")
        # 也可以添加到响应头
        response['X-Request-Duration'] = f"{duration:.3f}s"
        return response