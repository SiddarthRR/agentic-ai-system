import os
from fastapi import FastAPI
from orchestrator.planner import plan_task
from message_queue.redis_client import push_queue
from streaming.sse import event_stream
from fastapi.responses import HTMLResponse
from fastapi.responses import StreamingResponse

app = FastAPI()

@app.get("/")
async def home():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    html_path = os.path.join(base_dir, "templates", "index.html")

    with open(html_path, "r", encoding="utf-8") as f:
        return HTMLResponse(f.read())

@app.get("/stream")
async def stream():
    return StreamingResponse(event_stream(), media_type="text/event-stream")
