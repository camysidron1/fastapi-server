# Content Fetcher API

A simple FastAPI server for fetching and proxying web content.

## Installation

```bash
pip install -r requirements.txt
```

## Running

```bash
python main.py
```

Or with uvicorn directly:

```bash
uvicorn main:app --reload
```

## Endpoints

- `GET /` - Root endpoint
- `POST /fetch-content` - Fetch content from a URL
- `POST /webhook/register` - Register a webhook endpoint
- `POST /proxy` - Proxy requests to external services
- `GET /health-check` - Check health of services
- `POST /image/preview` - Generate preview metadata for images

## Example Usage

```bash
# Fetch content
curl -X POST http://localhost:8000/fetch-content \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com"}'

# Register webhook
curl -X POST http://localhost:8000/webhook/register \
  -H "Content-Type: application/json" \
  -d '{"callback_url": "https://your-webhook.com/callback", "event_type": "user.created"}'
```
