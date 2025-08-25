"""
WebSocket consumer for real-time log file updates.
Handles WebSocket connections and broadcasts log updates to connected clients.
"""

import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from libs.log_watcher_utils import log_watcher
from constants.log_constants import WEBSOCKET_GROUP_NAME


class LogWatcherConsumer(AsyncWebsocketConsumer):
    """WebSocket consumer for log watching."""
    
    async def connect(self):
        """Handle WebSocket connection."""
        # Join the log watchers group
        await self.channel_layer.group_add(
            WEBSOCKET_GROUP_NAME,
            self.channel_name
        )
        
        await self.accept()
        
        # Send connection confirmation
        await self.send(text_data=json.dumps({
            'type': 'connection_status',
            'message': 'Connected to log watcher'
        }))
        
        # Start watching if not already watching
        if not log_watcher.is_watching:
            log_watcher.start_watching(self._log_callback)
    
    async def disconnect(self, close_code):
        """Handle WebSocket disconnection."""
        # Leave the log watchers group
        await self.channel_layer.group_discard(
            WEBSOCKET_GROUP_NAME,
            self.channel_name
        )
    
    async def receive(self, text_data):
        """Handle incoming WebSocket messages."""
        try:
            data = json.loads(text_data)
            message_type = data.get('type', '')
            
            if message_type == 'get_last_lines':
                # Send last N lines
                num_lines = data.get('num_lines', 10)
                lines = log_watcher.get_last_lines(num_lines)
                
                await self.send(text_data=json.dumps({
                    'type': 'last_lines',
                    'lines': lines,
                    'count': len(lines)
                }))
                
            elif message_type == 'start_watching':
                # Start watching
                if not log_watcher.is_watching:
                    log_watcher.start_watching(self._log_callback)
                
                await self.send(text_data=json.dumps({
                    'type': 'watching_status',
                    'status': 'started'
                }))
                
            elif message_type == 'stop_watching':
                # Stop watching
                log_watcher.stop_watching()
                
                await self.send(text_data=json.dumps({
                    'type': 'watching_status',
                    'status': 'stopped'
                }))
                
        except json.JSONDecodeError:
            await self.send(text_data=json.dumps({
                'type': 'error',
                'message': 'Invalid JSON format'
            }))
        except Exception as e:
            await self.send(text_data=json.dumps({
                'type': 'error',
                'message': str(e)
            }))
    
    def _log_callback(self, line):
        """Callback function for log updates."""
        # This will be called from the watcher thread
        # We need to schedule the async broadcast
        import asyncio
        
        try:
            loop = asyncio.get_event_loop()
            if loop.is_running():
                asyncio.create_task(self._broadcast_log_update(line))
        except RuntimeError:
            # No event loop running, skip this update
            pass
    
    async def _broadcast_log_update(self, line):
        """Broadcast log update to all connected clients."""
        await self.channel_layer.group_send(
            WEBSOCKET_GROUP_NAME,
            {
                'type': 'log_update',
                'content': line
            }
        )
    
    async def log_update(self, event):
        """Handle log update messages."""
        # Send log update to WebSocket
        await self.send(text_data=json.dumps({
            'type': 'log_update',
            'content': event['content']
        }))
