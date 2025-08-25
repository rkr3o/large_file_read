"""
Log watcher views for API endpoints.
Handles HTTP requests for log watching operations.
"""

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from apps.controllers.log_watcher_controller import (
    GetLastLinesController,
    StartWatchingController,
    StopWatchingController,
    GetFileStatusController,
    CreateSampleLogController,
    AppendLogController
)
from apps.serializers.log_watcher_serializer import (
    GetLastLinesSerializer,
    StartWatchingSerializer,
    StopWatchingSerializer,
    GetFileStatusSerializer,
    CreateSampleLogSerializer,
    AppendLogSerializer
)


class GetLastLinesView(APIView):
    """View for getting the last N lines from log file."""
    
    def get(self, request):
        ser = GetLastLinesSerializer(data=request.query_params)
        ser.is_valid(raise_exception=True)
        
        instance = GetLastLinesController(ser.validated_data)
        instance()
        
        if "error" in instance.result:
            return Response(instance.result, status=status.HTTP_400_BAD_REQUEST)
        
        return Response(instance.result, status=status.HTTP_200_OK)


class StartWatchingView(APIView):
    """View for starting log file watching."""
    
    def get(self, request):
        ser = StartWatchingSerializer(data=request.query_params)
        ser.is_valid(raise_exception=True)
        
        instance = StartWatchingController(ser.validated_data)
        instance()
        
        if "error" in instance.result:
            return Response(instance.result, status=status.HTTP_400_BAD_REQUEST)
        
        return Response(instance.result, status=status.HTTP_200_OK)


class StopWatchingView(APIView):
    """View for stopping log file watching."""
    
    def get(self, request):
        ser = StopWatchingSerializer(data=request.query_params)
        ser.is_valid(raise_exception=True)
        
        instance = StopWatchingController(ser.validated_data)
        instance()
        
        if "error" in instance.result:
            return Response(instance.result, status=status.HTTP_400_BAD_REQUEST)
        
        return Response(instance.result, status=status.HTTP_200_OK)


class GetFileStatusView(APIView):
    """View for getting log file status."""
    
    def get(self, request):
        ser = GetFileStatusSerializer(data=request.query_params)
        ser.is_valid(raise_exception=True)
        
        instance = GetFileStatusController(ser.validated_data)
        instance()
        
        if "error" in instance.result:
            return Response(instance.result, status=status.HTTP_400_BAD_REQUEST)
        
        return Response(instance.result, status=status.HTTP_200_OK)


class CreateSampleLogView(APIView):
    """View for creating a sample log file."""
    
    def post(self, request):
        ser = CreateSampleLogSerializer(data=request.data)
        ser.is_valid(raise_exception=True)
        
        instance = CreateSampleLogController(ser.validated_data)
        instance()
        
        if "error" in instance.result:
            return Response(instance.result, status=status.HTTP_400_BAD_REQUEST)
        
        return Response(instance.result, status=status.HTTP_200_OK)


class AppendLogView(APIView):
    """View for appending a message to log file."""
    
    def post(self, request):
        ser = AppendLogSerializer(data=request.data)
        ser.is_valid(raise_exception=True)
        
        instance = AppendLogController(ser.validated_data)
        instance()
        
        if "error" in instance.result:
            return Response(instance.result, status=status.HTTP_400_BAD_REQUEST)
        
        return Response(instance.result, status=status.HTTP_200_OK)
