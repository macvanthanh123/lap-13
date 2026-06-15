from __future__ import annotations

import time
import uuid

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from structlog.contextvars import bind_contextvars, clear_contextvars


class CorrelationIdMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Clear contextvars để tránh leak dữ liệu giữa các request
        clear_contextvars()

        # Lấy request id từ header hoặc tạo mới
        correlation_id = request.headers.get("x-request-id")

        if not correlation_id:
            correlation_id = f"req-{uuid.uuid4().hex[:8]}"

        # Bind vào structlog context
        bind_contextvars(correlation_id=correlation_id)

        request.state.correlation_id = correlation_id

        start = time.perf_counter()

        response = await call_next(request)

        elapsed_ms = round((time.perf_counter() - start) * 1000, 2)

        # Thêm vào response headers
        response.headers["x-request-id"] = correlation_id
        response.headers["x-response-time-ms"] = str(elapsed_ms)

        return response