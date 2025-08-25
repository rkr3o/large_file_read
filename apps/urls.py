from django.urls import path
from apps.views.log_watcher_views import (
    GetLastLinesView,
    StartWatchingView,
    StopWatchingView,
    GetFileStatusView,
    CreateSampleLogView,
    AppendLogView
)

# HTTP API URLs
log_watcher_urls = [
    path("last-lines/", GetLastLinesView.as_view(), name="get-last-lines"),
    path("start-watching/", StartWatchingView.as_view(), name="start-watching"),
    path("stop-watching/", StopWatchingView.as_view(), name="stop-watching"),
    path("file-status/", GetFileStatusView.as_view(), name="file-status"),
    path("create-sample/", CreateSampleLogView.as_view(), name="create-sample"),
    path("append/", AppendLogView.as_view(), name="append-log"),
]

urlpatterns = log_watcher_urls
