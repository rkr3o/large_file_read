"""
Log watcher constants for the Django web service.
Defines file paths, WebSocket settings, and configuration values.
"""

import os

# Log file configuration
LOG_FILE_NAME = "log.txt"
LOG_FILE_PATH = os.path.join(os.getcwd(), LOG_FILE_NAME)

# WebSocket configuration
WEBSOCKET_GROUP_NAME = "log_watchers"
WEBSOCKET_MESSAGE_TYPE = "log_update"

# File watching configuration
WATCH_INTERVAL = 100  # milliseconds
INITIAL_DELAY = 5000  # milliseconds
MAX_LINES_TO_SHOW = 10

# Message types
MESSAGE_TYPES = {
    'log_update': 'log_update',
    'connection_status': 'connection_status',
    'error': 'error'
}

# Error messages
ERROR_MESSAGES = {
    'file_not_found': 'Log file not found',
    'file_not_readable': 'Log file is not readable',
    'file_too_large': 'Log file is too large to process',
    'websocket_error': 'WebSocket connection error'
}

# Success messages
SUCCESS_MESSAGES = {
    'file_watching_started': 'File watching started successfully',
    'client_connected': 'Client connected successfully',
    'client_disconnected': 'Client disconnected'
}

# File size limits (in bytes)
MAX_FILE_SIZE = 1024 * 1024 * 1024  # 1GB
CHUNK_SIZE = 8192  # 8KB chunks for reading


def raise_error(message):
    """Raise a validation error with the given message."""
    from rest_framework import serializers
    raise serializers.ValidationError(message)
