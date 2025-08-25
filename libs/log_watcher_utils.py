"""
Log watcher utility functions for the Django web service.
Handles log file operations, file watching, and WebSocket messaging.
"""

import os
import time
import threading
from typing import List, Optional, Callable
from constants.log_constants import (
    LOG_FILE_PATH,
    MAX_LINES_TO_SHOW,
    MAX_FILE_SIZE,
    CHUNK_SIZE,
    ERROR_MESSAGES
)


class LogFileWatcher:
    """Class for watching and reading log files."""
    
    def __init__(self, file_path: str = LOG_FILE_PATH):
        self.file_path = file_path
        self.last_position = 0
        self.is_watching = False
        self.watcher_thread = None
        self.callback = None
        
    def get_last_lines(self, num_lines: int = MAX_LINES_TO_SHOW) -> List[str]:
        """
        Get the last N lines from the log file.
        
        Args:
            num_lines: Number of lines to retrieve
            
        Returns:
            List of last N lines from the file
        """
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(ERROR_MESSAGES['file_not_found'])
            
        if not os.access(self.file_path, os.R_OK):
            raise PermissionError(ERROR_MESSAGES['file_not_readable'])
            
        try:
            with open(self.file_path, 'r', encoding='utf-8') as file:
                # Read the entire file into memory
                lines = file.readlines()
                
                # Get the last N lines
                last_lines = lines[-num_lines:] if len(lines) > num_lines else lines
                
                # Clean up lines (remove trailing newlines)
                return [line.rstrip('\n') for line in last_lines]
                
        except Exception as e:
            raise Exception(f"Error reading log file: {str(e)}")
    
    def get_file_size(self) -> int:
        """Get the current size of the log file."""
        try:
            return os.path.getsize(self.file_path)
        except OSError:
            return 0
    
    def get_new_lines(self) -> List[str]:
        """
        Get new lines since the last read position.
        
        Returns:
            List of new lines
        """
        if not os.path.exists(self.file_path):
            return []
            
        try:
            current_size = self.get_file_size()
            
            if current_size < self.last_position:
                # File was truncated, reset position
                self.last_position = 0
                
            if current_size == self.last_position:
                # No new content
                return []
                
            new_lines = []
            with open(self.file_path, 'r', encoding='utf-8') as file:
                file.seek(self.last_position)
                
                while True:
                    line = file.readline()
                    if not line:
                        break
                    new_lines.append(line.rstrip('\n'))
                    
            self.last_position = current_size
            return new_lines
            
        except Exception as e:
            print(f"Error reading new lines: {str(e)}")
            return []
    
    def start_watching(self, callback: Callable[[str], None]):
        """
        Start watching the log file for changes.
        
        Args:
            callback: Function to call when new lines are found
        """
        if self.is_watching:
            return
            
        self.callback = callback
        self.is_watching = True
        
        # Initialize position to current file size
        self.last_position = self.get_file_size()
        
        # Start watching thread
        self.watcher_thread = threading.Thread(target=self._watch_loop, daemon=True)
        self.watcher_thread.start()
    
    def stop_watching(self):
        """Stop watching the log file."""
        self.is_watching = False
        if self.watcher_thread:
            self.watcher_thread.join(timeout=1)
    
    def _watch_loop(self):
        """Internal loop for watching file changes."""
        while self.is_watching:
            try:
                new_lines = self.get_new_lines()
                
                for line in new_lines:
                    if self.callback and line.strip():
                        self.callback(line)
                        
                time.sleep(0.1)  # Check every 100ms
                
            except Exception as e:
                print(f"Error in watch loop: {str(e)}")
                time.sleep(1)  # Wait longer on error


def create_sample_log_file(num_lines: int = 20, file_path: str = LOG_FILE_PATH):
    """
    Create a sample log file for testing.
    
    Args:
        file_path: Path to create the log file
        num_lines: Number of sample lines to create
    """
    import datetime
    
    with open(file_path, 'w') as file:
        for i in range(num_lines):
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            file.write(f"[{timestamp}] Sample log entry {i+1}\n")


def append_to_log_file(message: str, file_path: str = LOG_FILE_PATH):
    """
    Append a message to the log file.
    
    Args:
        file_path: Path to the log file
        message: Message to append
    """
    import datetime
    
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {message}\n"
    
    with open(file_path, 'a') as file:
        file.write(log_entry)


# Global watcher instance
log_watcher = LogFileWatcher()
