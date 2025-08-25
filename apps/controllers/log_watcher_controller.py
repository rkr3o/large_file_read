"""
Log watcher controller for handling log file operations.
Contains business logic for log watching, file operations, and WebSocket messaging.
"""

from libs.log_watcher_utils import log_watcher, create_sample_log_file, append_to_log_file
from constants.log_constants import MAX_LINES_TO_SHOW, ERROR_MESSAGES
import os


class GetLastLinesController:
    """Controller for getting the last N lines from log file."""
    
    def __init__(self, data=None):
        self.data = data or {}
        self.num_lines = self.data.get("num_lines", MAX_LINES_TO_SHOW)
        self.result = {}
    
    def __call__(self):
        try:
            lines = log_watcher.get_last_lines(self.num_lines)
            self.result = {
                'lines': lines,
                'count': len(lines),
                'file_path': log_watcher.file_path
            }
        except Exception as e:
            self.result = {"error": str(e)}


class StartWatchingController:
    """Controller for starting log file watching."""
    
    def __init__(self, data=None):
        self.data = data or {}
        self.result = {}
    
    def __call__(self):
        try:
            if not log_watcher.is_watching:
                # Start watching (callback will be set by WebSocket consumer)
                log_watcher.start_watching(lambda line: None)  # Placeholder callback
                
            self.result = {
                'status': 'watching_started',
                'file_path': log_watcher.file_path,
                'is_watching': log_watcher.is_watching
            }
        except Exception as e:
            self.result = {"error": str(e)}


class StopWatchingController:
    """Controller for stopping log file watching."""
    
    def __init__(self, data=None):
        self.data = data or {}
        self.result = {}
    
    def __call__(self):
        try:
            log_watcher.stop_watching()
            self.result = {
                'status': 'watching_stopped',
                'is_watching': log_watcher.is_watching
            }
        except Exception as e:
            self.result = {"error": str(e)}


class GetFileStatusController:
    """Controller for getting log file status."""
    
    def __init__(self, data=None):
        self.data = data or {}
        self.result = {}
    
    def __call__(self):
        try:
            file_size = log_watcher.get_file_size()
            self.result = {
                'file_path': log_watcher.file_path,
                'file_size': file_size,
                'is_watching': log_watcher.is_watching,
                'last_position': log_watcher.last_position,
                'exists': log_watcher.file_path.exists() if hasattr(log_watcher.file_path, 'exists') else os.path.exists(log_watcher.file_path)
            }
        except Exception as e:
            self.result = {"error": str(e)}


class CreateSampleLogController:
    """Controller for creating a sample log file."""
    
    def __init__(self, data=None):
        self.data = data or {}
        self.num_lines = self.data.get("num_lines", 20)
        self.result = {}
    
    def __call__(self):
        try:
            create_sample_log_file(self.num_lines)
            self.result = {
                'status': 'sample_created',
                'num_lines': self.num_lines,
                'file_path': log_watcher.file_path
            }
        except Exception as e:
            self.result = {"error": str(e)}


class AppendLogController:
    """Controller for appending a message to log file."""
    
    def __init__(self, data=None):
        self.data = data or {}
        self.message = self.data.get("message", "")
        self.result = {}
    
    def __call__(self):
        try:
            if not self.message:
                raise ValueError("Message is required")
                
            append_to_log_file(self.message)
            self.result = {
                'status': 'message_appended',
                'message': self.message,
                'file_path': log_watcher.file_path
            }
        except Exception as e:
            self.result = {"error": str(e)}
