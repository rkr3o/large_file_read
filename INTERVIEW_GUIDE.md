## Log Watcher – Runbook, Explanation, and Interview Notes

### Quick Start
- Prereqs: Python 3.12+, macOS/Linux.
- Clone and enter:
```bash
git clone https://github.com/rkr3o/large_file_read.git
cd large_file_read
```
- Create venv and install deps:
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```
- Migrate DB:
```bash
python manage.py migrate
```
- Start ASGI server (for WebSockets):
```bash
pip install daphne
daphne -b 0.0.0.0 -p 8000 config.asgi:application
```
- Open UI: http://127.0.0.1:8000
  - WebSocket: `ws://127.0.0.1:8000/ws/logs/`

### Useful API Calls
- Create sample log (20 lines):
```bash
curl -X POST http://127.0.0.1:8000/api/logs/create-sample/ -H 'Content-Type: application/json' -d '{}'
```
- Append a line:
```bash
curl -X POST http://127.0.0.1:8000/api/logs/append/ -H 'Content-Type: application/json' -d '{"message":"hello"}'
```
- Last N lines:
```bash
curl 'http://127.0.0.1:8000/api/logs/last-lines/?num_lines=10'
```
- Start/Stop watching:
```bash
curl 'http://127.0.0.1:8000/api/logs/start-watching/'
curl 'http://127.0.0.1:8000/api/logs/stop-watching/'
```

### What This App Does
- Real-time log viewing in a browser.
- REST APIs for creating/appending/reading logs.
- WebSocket pushes new lines to connected clients.

### Architecture (Explain to interviewer)
- Backend: Django + DRF for HTTP; Django Channels for WebSockets; Daphne as ASGI server.
- Channel layer: In-memory (fine for demo). Swap to Redis in prod (`channels-redis`).
- File watcher: `libs/log_watcher_utils.LogFileWatcher`
  - Tracks `last_position`, detects truncation, reads new lines, calls a callback.
- WebSocket consumer: `apps/consumers.LogWatcherConsumer`
  - On connect, joins group and optionally starts the watcher.
  - Background thread emits via `async_to_sync(self._broadcast_log_update)` to safely cross thread→async boundary.
  - Messages: `connection_status`, `last_lines`, `log_update`, `watching_status`.
- Frontend: `templates/index.html` plain HTML/JS
  - Connects to `/ws/logs/`; shows lines and counters; provides buttons.

### Key Files to Mention
- `config/asgi.py`: ProtocolTypeRouter for http/websocket + URLRouter.
- `config/routing.py`: `re_path(r'ws/logs/$', LogWatcherConsumer.as_asgi())`
- `apps/consumers.py`: WebSocket logic, async broadcast, thread callback.
- `libs/log_watcher_utils.py`: File reading and watch loop.
- `apps/views/log_watcher_views.py`: REST endpoints.
- `apps/urls.py` and `config/urls.py`: HTTP routes.

### Why These Choices
- ASGI (Daphne) needed for WebSockets; WSGI cannot handle sockets.
- `async_to_sync` bridges thread callbacks to async consumer safely.
- Simple sleep-based polling (100ms) keeps CPU reasonable and latency low.

### Trade-offs & Extensions
- Scale-out: Use Redis channel layer; run multiple Daphne workers.
- Log rotation: Detect inode change and reopen file.
- Backpressure: Batch updates or limit queue; drop on overload.
- Security: Add auth to APIs and WebSocket; tighten CORS; sanitize outputs.
- Observability: Add structured logging/metrics.

### Common Issues
- 404 on `/ws/logs/`: Ensure running Daphne, not `runserver`.
- CORS/WebSocket mixed content: Use `wss` behind TLS in prod.
- Permissions: Ensure the process can read the log file path.

### Stop/Start Helpers
- Stop Daphne:
```bash
pkill -f "daphne -b 0.0.0.0 -p 8000"
```
- Start Daphne again:
```bash
source .venv/bin/activate
daphne -b 0.0.0.0 -p 8000 config.asgi:application
```

### Repo
- GitHub: `https://github.com/rkr3o/large_file_read.git`


