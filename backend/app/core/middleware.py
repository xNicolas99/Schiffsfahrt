from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from urllib.parse import urlparse

class ProxyMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        forwarded_proto = request.headers.get("X-Forwarded-Proto")
        if forwarded_proto:
            request.scope["scheme"] = forwarded_proto

        forwarded_host = request.headers.get("X-Forwarded-Host")
        forwarded_port = request.headers.get("X-Forwarded-Port")

        if forwarded_host:
            host = forwarded_host.split(':')[0]
            port = int(forwarded_port) if forwarded_port else (443 if forwarded_proto == 'https' else 80)
            request.scope["server"] = (host, port)

            headers = dict(request.scope["headers"])
            headers[b"host"] = f"{host}:{port}".encode() if forwarded_port else host.encode()
            request.scope["headers"] = [(k, v) for k, v in headers.items()]

        return await call_next(request)
