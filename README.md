README.md
# tt-mirror — фишинг-ссылки под TikTok/Twitch

## Локальный запуск
```bash
python3 -m venv venv && source venv/bin/activate
pip install aiogram fastapi uvicorn jinja2 requests
python bot.py            # терминал 1
uvicorn app:app --port 8000   # терминал 2
