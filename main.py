from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx
import asyncio

app = FastAPI(title="Content Fetcher API")


class URLRequest(BaseModel):
    url: str


class WebhookConfig(BaseModel):
    callback_url: str
    event_type: str


class ProxyRequest(BaseModel):
    target_url: str
    headers: dict = {}


@app.get("/")
async def root():
    return {"message": "Content Fetcher API"}


@app.post("/fetch-content")
async def fetch_content(request: URLRequest):
    """Fetch content from a given URL"""
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(request.url, timeout=10.0)
            return {
                "status_code": response.status_code,
                "content": response.text[:1000],
                "headers": dict(response.headers)
            }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/webhook/register")
async def register_webhook(config: WebhookConfig):
    """Register a webhook for event notifications"""
    # Simulate webhook registration by testing the endpoint
    try:
        async with httpx.AsyncClient() as client:
            test_payload = {
                "event": config.event_type,
                "status": "test",
                "message": "Webhook registration test"
            }
            response = await client.post(
                config.callback_url,
                json=test_payload,
                timeout=5.0
            )
            return {
                "message": "Webhook registered successfully",
                "test_status": response.status_code,
                "callback_url": config.callback_url
            }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to register webhook: {str(e)}")


@app.post("/proxy")
async def proxy_request(request: ProxyRequest):
    """Proxy requests to external services"""
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                request.target_url,
                headers=request.headers,
                timeout=10.0
            )
            return {
                "proxied_status": response.status_code,
                "proxied_content": response.text,
                "proxied_headers": dict(response.headers)
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Proxy error: {str(e)}")


@app.get("/health-check")
async def health_check(service_url: str = None):
    """Check health of external services"""
    if not service_url:
        return {"status": "healthy", "service": "self"}

    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(service_url, timeout=5.0)
            return {
                "service_url": service_url,
                "status": "reachable" if response.status_code == 200 else "degraded",
                "status_code": response.status_code
            }
    except Exception as e:
        return {
            "service_url": service_url,
            "status": "unreachable",
            "error": str(e)
        }


@app.post("/image/preview")
async def generate_preview(request: URLRequest):
    """Generate preview metadata for images"""
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(request.url, timeout=10.0)
            content_type = response.headers.get("content-type", "")
            return {
                "url": request.url,
                "content_type": content_type,
                "size": len(response.content),
                "preview_available": "image" in content_type
            }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
