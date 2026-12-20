"""
FastAPI: /v/{sid} — заглушка-маскировка, /claim — Mini App, /preview.jpg — og:image.
При переходе по ссылке шлёт боту уведомление «жертва перешла».
"""
import os
from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.templating import Jinja2Templates
import requests

BOT_TOKEN = os.getenv("BOT_TOKEN", "ВСТАВЬ_ТОКЕН")
ADMIN_ID = int(os.getenv("ADMIN_ID", "123456789"))
BASE = os.getenv("BASE", "http://127.0.0.1:8000")

app = FastAPI()
tpl = Jinja2Templates(directory="templates")
PREVIEW = Path(file).with_name("preview.jpg")

# in-memory: short_id -> {"url": ..., "type": ...}
STORE = {}

TITLES = {
    "tiktok":  ("Видео недоступно в вашем регионе", "Автор скрыл это видео. Забери бонус."),
    "twitch":  ("Стрим завершён", "Стример раздаёт NFT-подарки зрителям."),
    "vk":      ("Видео недоступно", "Забери бонус."),
    "youtube": ("Видео недоступно в вашем регионе", "Забери бонус."),
    "other":   ("Видео недоступно", "Забери бонус."),
}

@app.get("/v/{sid}", response_class=HTMLResponse)
async def video_page(request: Request, sid: str):
    meta = STORE.get(sid, {"type": "tiktok"})
    t, s = TITLES.get(meta["type"], TITLES["tiktok"])
    return tpl.TemplateResponse("video.html", {
        "request": request, "sid": sid, "title": t, "subtitle": s,
        "preview": f"{BASE}/preview.jpg"
    })

@app.get("/claim", response_class=HTMLResponse)
async def claim(request: Request, sid: str = ""):
    return tpl.TemplateResponse("claim.html", {"request": request, "sid": sid})

@app.get("/preview.jpg")
async def preview():
    if PREVIEW.exists():
        return FileResponse(PREVIEW, media_type="image/jpeg")
    return HTMLResponse("", status_code=404)

# === Уведомление бота о переходе ===
@app.post("/visit/{sid}")
async def visit(sid: str):
    requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        json={"chat_id": ADMIN_ID, "text": f"✅ Жертва перешла по ссылке {sid}"}
    )
    return {"ok": True}
