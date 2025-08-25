"""
Log watcher serializers for API responses.
Handles data formatting for log watching operations.
"""

from rest_framework import serializers
from constants.log_constants import raise_error


class GetLastLinesSerializer(serializers.BaseSerializer):
    """Serializer for getting last lines request."""
    
    def to_internal_value(self, data):
        num_lines = data.get("num_lines", 10)
        
        try:
            num_lines = int(num_lines)
            if num_lines <= 0:
                raise_error("Number of lines must be positive")
        except (ValueError, TypeError):
            raise_error("Number of lines must be a valid integer")
        
        return {
            "num_lines": num_lines
        }
    
    def to_representation(self, instance):
        return instance


class StartWatchingSerializer(serializers.BaseSerializer):
    """Serializer for start watching request."""
    
    def to_internal_value(self, data):
        # No input data expected for GET, so just return empty dict
        return {}
    
    def to_representation(self, instance):
        return instance


class StopWatchingSerializer(serializers.BaseSerializer):
    """Serializer for stop watching request."""
    
    def to_internal_value(self, data):
        # No input data expected for GET, so just return empty dict
        return {}
    
    def to_representation(self, instance):
        return instance


class GetFileStatusSerializer(serializers.BaseSerializer):
    """Serializer for get file status request."""
    
    def to_internal_value(self, data):
        # No input data expected for GET, so just return empty dict
        return {}
    
    def to_representation(self, instance):
        return instance


class CreateSampleLogSerializer(serializers.BaseSerializer):
    """Serializer for create sample log request."""
    
    def to_internal_value(self, data):
        num_lines = data.get("num_lines", 20)
        
        try:
            num_lines = int(num_lines)
            if num_lines <= 0:
                raise_error("Number of lines must be positive")
        except (ValueError, TypeError):
            raise_error("Number of lines must be a valid integer")
        
        return {
            "num_lines": num_lines
        }
    
    def to_representation(self, instance):
        return instance


class AppendLogSerializer(serializers.BaseSerializer):
    """Serializer for append log request."""
    
    def to_internal_value(self, data):
        message = data.get("message", "")
        
        if not message or not message.strip():
            raise_error("Message is required")
        
        return {
            "message": message.strip()
        }
    
    def to_representation(self, instance):
        return instance


class LogLineSerializer(serializers.BaseSerializer):
    """Serializer for individual log line."""
    
    def to_internal_value(self, data):
        return data
    
    def to_representation(self, instance):
        return {
            'content': instance
        }


class LogUpdateSerializer(serializers.BaseSerializer):
    """Serializer for log update WebSocket messages."""
    
    def to_internal_value(self, data):
        return data
    
    def to_representation(self, instance):
        return {
            'type': 'log_update',
            'content': instance
        }
