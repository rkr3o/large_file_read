"""
WebSocket routing configuration for the log watcher application.
"""

from django.urls import re_path
from apps.consumers import LogWatcherConsumer

websocket_urlpatterns = [
    re_path(r'ws/logs/$', LogWatcherConsumer.as_asgi()),
]
