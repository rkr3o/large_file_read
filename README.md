# Log Watcher - Real-time Log Monitoring Service

A Django-based real-time log file monitoring service that provides WebSocket-based live updates, similar to the `tail -f` command in UNIX. This project follows a clean architecture pattern with controllers, serializers, and views.

## 🚀 Features

- **Real-time Log Monitoring**: Watch log files for changes in real-time
- **WebSocket Support**: Live updates without page refresh
- **HTTP API**: RESTful endpoints for log operations
- **Web Interface**: Beautiful, responsive web client
- **File Operations**: Get last N lines, append messages, create sample logs
- **Multiple Client Support**: Handle multiple WebSocket connections
- **Error Handling**: Comprehensive error handling and validation

## 🏗️ Architecture

This project follows the same clean architecture pattern as the browser control service:

```
├── apps/
│   ├── controllers/     # Business logic
│   ├── serializers/     # Data validation and formatting
│   ├── views/          # HTTP request handling
│   └── consumers.py    # WebSocket handling
├── libs/
│   └── log_watcher_utils.py  # Core log watching utilities
├── constants/
│   └── log_constants.py      # Configuration constants
├── config/
│   ├── settings.py     # Django settings
│   ├── urls.py         # URL routing
│   ├── asgi.py         # ASGI configuration
│   └── routing.py      # WebSocket routing
└── templates/
    └── index.html      # Web client interface
```

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Migrations
```bash
python manage.py migrate
```

### 3. Start the Server
```bash
python manage.py runserver
```

### 4. Access the Application
- **Web Interface**: http://localhost:8000
- **API Documentation**: http://localhost:8000/api-auth/

## 📡 API Endpoints

### HTTP API Endpoints

#### Get Last Lines
```bash
GET /api/logs/last-lines/?num_lines=10
```

**Response:**
```json
{
    "lines": ["[2024-01-01 12:00:00] Log entry 1", "..."],
    "count": 10,
    "file_path": "/path/to/log.txt"
}
```

#### Start Watching
```bash
GET /api/logs/start-watching/
```

#### Stop Watching
```bash
GET /api/logs/stop-watching/
```

#### Get File Status
```bash
GET /api/logs/file-status/
```

#### Create Sample Log
```bash
POST /api/logs/create-sample/
Content-Type: application/json

{
    "num_lines": 20
}
```

#### Append Message
```bash
POST /api/logs/append/
Content-Type: application/json

{
    "message": "New log entry"
}
```

### WebSocket Endpoints

#### Connect to WebSocket
```javascript
const socket = new WebSocket('ws://localhost:8000/ws/logs/');
```

#### WebSocket Messages

**Get Last Lines:**
```json
{
    "type": "get_last_lines",
    "num_lines": 10
}
```

**Start Watching:**
```json
{
    "type": "start_watching"
}
```

**Stop Watching:**
```json
{
    "type": "stop_watching"
}
```

## 🎯 Web Interface Features

The web interface provides:

- **Real-time Updates**: Live log updates via WebSocket
- **Interactive Controls**: Start/stop watching, get last lines
- **Message Input**: Add new log entries
- **Statistics**: Line count, file size, update count
- **Responsive Design**: Works on desktop and mobile
- **Auto-scroll**: Automatically scrolls to new entries
- **Connection Status**: Shows WebSocket connection status

## 🔧 Development

### Project Structure Benefits

1. **Separation of Concerns**: Controllers handle business logic, views handle HTTP, serializers handle data formatting
2. **Reusability**: Utility functions in `libs/` can be shared across the application
3. **Maintainability**: Constants are centralized and easy to update
4. **Testability**: Each layer can be tested independently
5. **Scalability**: Easy to add new features following the same pattern

### Adding New Features

1. **Add constants** in `constants/log_constants.py`
2. **Add utilities** in `libs/log_watcher_utils.py`
3. **Add business logic** in `apps/controllers/log_watcher_controller.py`
4. **Add serializers** in `apps/serializers/log_watcher_serializer.py`
5. **Add views** in `apps/views/log_watcher_views.py`
6. **Add URLs** in `apps/urls.py`

## 🧪 Testing

### Manual Testing
1. Start the server
2. Open http://localhost:8000
3. Click "Create Sample" to generate test logs
4. Click "Start Watching" to begin real-time monitoring
5. Use "Add Message" to append new log entries
6. Watch real-time updates in the web interface

### API Testing
```bash
# Get last 10 lines
curl "http://localhost:8000/api/logs/last-lines/?num_lines=10"

# Create sample log
curl -X POST "http://localhost:8000/api/logs/create-sample/" \
     -H "Content-Type: application/json" \
     -d '{"num_lines": 20}'

# Append message
curl -X POST "http://localhost:8000/api/logs/append/" \
     -H "Content-Type: application/json" \
     -d '{"message": "Test log entry"}'
```

## 🔒 Security Considerations

- Input validation for all parameters
- File path validation to prevent directory traversal
- WebSocket connection validation
- Error handling for failed operations
- CSRF exemption for API endpoints (consider adding authentication for production)

## 🌐 Platform Support

This implementation works on:
- **macOS**: Full support with file watching
- **Linux**: Full support with file watching
- **Windows**: Basic support (file watching may have limitations)

## 📝 Error Handling

All endpoints return appropriate HTTP status codes:

- `200 OK`: Successful operation
- `400 Bad Request`: Invalid parameters or validation errors
- `500 Internal Server Error`: Server-side errors

Error responses follow a consistent format:
```json
{
    "error": "Error description"
}
```

## 🚀 Performance Optimizations

- **Efficient File Reading**: Uses file position tracking to read only new content
- **Memory Management**: Processes large files in chunks
- **WebSocket Optimization**: Broadcasts updates to all connected clients
- **Threading**: File watching runs in a separate thread

## 📄 License

This project is for educational and development purposes.

## 🤝 Contributing

1. Follow the existing code structure
2. Add tests for new features
3. Update documentation
4. Use the established patterns (controllers, serializers, views)

## 🔄 Migration from Java Spring Boot

This Django implementation provides the same functionality as the original Java Spring Boot version:

| Feature | Java Spring Boot | Django Python |
|---------|------------------|---------------|
| Real-time updates | WebSocket + STOMP | WebSocket + Channels |
| File watching | Scheduled polling | Thread-based watching |
| HTTP API | Spring REST | Django REST Framework |
| Web client | SockJS + STOMP | Native WebSocket |
| Architecture | MVC | MVC (Views/Controllers/Serializers) |

The Django version offers:
- **Simpler setup**: No JVM required
- **Better performance**: Python's async capabilities
- **Cleaner code**: Django's elegant patterns
- **Easier deployment**: Standard Python deployment
- **Rich ecosystem**: Django's extensive libraries
