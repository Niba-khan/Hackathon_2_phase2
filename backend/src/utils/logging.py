"""
Comprehensive error logging and monitoring for the Todo Web Application.

This module provides centralized logging and monitoring functionality
for the application.
"""

import logging
import sys
from datetime import datetime
from enum import Enum
from typing import Dict, Any, Optional
import json
import traceback
from functools import wraps


class LogLevel(Enum):
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogMetadata:
    """Container for log metadata."""
    
    def __init__(self, 
                 user_id: Optional[str] = None,
                 request_id: Optional[str] = None,
                 session_id: Optional[str] = None,
                 ip_address: Optional[str] = None,
                 user_agent: Optional[str] = None):
        self.user_id = user_id
        self.request_id = request_id
        self.session_id = session_id
        self.ip_address = ip_address
        self.user_agent = user_agent


class ApplicationLogger:
    """Centralized application logger with enhanced features."""
    
    def __init__(self, 
                 name: str = "TodoWebApp",
                 level: LogLevel = LogLevel.INFO,
                 log_file: Optional[str] = None):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level.value)
        
        # Prevent duplicate handlers if logger already has handlers
        if not self.logger.handlers:
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            
            # Console handler
            console_handler = logging.StreamHandler(sys.stdout)
            console_handler.setFormatter(formatter)
            self.logger.addHandler(console_handler)
            
            # File handler if specified
            if log_file:
                file_handler = logging.FileHandler(log_file)
                file_handler.setFormatter(formatter)
                self.logger.addHandler(file_handler)
        
        self.name = name

    def _format_log_message(self, 
                           level: LogLevel, 
                           message: str, 
                           metadata: Optional[LogMetadata] = None,
                           extra_data: Optional[Dict[str, Any]] = None) -> str:
        """Format log message with metadata."""
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": level.value,
            "logger": self.name,
            "message": message
        }
        
        if metadata:
            meta_dict = {}
            if metadata.user_id: meta_dict["user_id"] = metadata.user_id
            if metadata.request_id: meta_dict["request_id"] = metadata.request_id
            if metadata.session_id: meta_dict["session_id"] = metadata.session_id
            if metadata.ip_address: meta_dict["ip_address"] = metadata.ip_address
            if metadata.user_agent: meta_dict["user_agent"] = metadata.user_agent
            log_entry["metadata"] = meta_dict
        
        if extra_data:
            log_entry["extra"] = extra_data
        
        return json.dumps(log_entry)

    def debug(self, 
              message: str, 
              metadata: Optional[LogMetadata] = None,
              extra_data: Optional[Dict[str, Any]] = None):
        formatted_msg = self._format_log_message(LogLevel.DEBUG, message, metadata, extra_data)
        self.logger.debug(formatted_msg)

    def info(self, 
             message: str, 
             metadata: Optional[LogMetadata] = None,
             extra_data: Optional[Dict[str, Any]] = None):
        formatted_msg = self._format_log_message(LogLevel.INFO, message, metadata, extra_data)
        self.logger.info(formatted_msg)

    def warning(self, 
                message: str, 
                metadata: Optional[LogMetadata] = None,
                extra_data: Optional[Dict[str, Any]] = None):
        formatted_msg = self._format_log_message(LogLevel.WARNING, message, metadata, extra_data)
        self.logger.warning(formatted_msg)

    def error(self, 
              message: str, 
              metadata: Optional[LogMetadata] = None,
              extra_data: Optional[Dict[str, Any]] = None,
              exc_info: bool = False):
        formatted_msg = self._format_log_message(LogLevel.ERROR, message, metadata, extra_data)
        self.logger.error(formatted_msg, exc_info=exc_info)

    def critical(self, 
                 message: str, 
                 metadata: Optional[LogMetadata] = None,
                 extra_data: Optional[Dict[str, Any]] = None,
                 exc_info: bool = False):
        formatted_msg = self._format_log_message(LogLevel.CRITICAL, message, metadata, extra_data)
        self.logger.critical(formatted_msg, exc_info=exc_info)


class Monitor:
    """Application monitoring utilities."""
    
    def __init__(self, logger: ApplicationLogger):
        self.logger = logger
        self.metrics = {}

    def log_exception(self, 
                     exc: Exception, 
                     context: str = "",
                     metadata: Optional[LogMetadata] = None):
        """Log an exception with full traceback."""
        tb_str = traceback.format_exc()
        extra_data = {
            "exception_type": type(exc).__name__,
            "exception_message": str(exc),
            "traceback": tb_str,
            "context": context
        }
        
        self.logger.error(
            f"Exception occurred: {type(exc).__name__}",
            metadata=metadata,
            extra_data=extra_data
        )

    def log_performance(self,
                       operation: str,
                       duration_ms: float,
                       metadata: Optional[LogMetadata] = None):
        """Log performance metrics for an operation."""
        extra_data = {
            "operation": operation,
            "duration_ms": duration_ms,
            "unit": "milliseconds"
        }
        
        self.logger.info(
            f"Performance metric: {operation} took {duration_ms}ms",
            metadata=metadata,
            extra_data=extra_data
        )

    def increment_counter(self, counter_name: str, value: int = 1):
        """Increment a named counter."""
        if counter_name not in self.metrics:
            self.metrics[counter_name] = 0
        self.metrics[counter_name] += value

    def get_counter(self, counter_name: str) -> int:
        """Get the current value of a counter."""
        return self.metrics.get(counter_name, 0)

    def reset_counter(self, counter_name: str):
        """Reset a counter to zero."""
        self.metrics[counter_name] = 0

    def log_metric(self, metric_name: str, value: Any, unit: str = ""):
        """Log a custom metric."""
        extra_data = {
            "metric_name": metric_name,
            "value": value,
            "unit": unit
        }
        
        self.logger.info(
            f"Metric: {metric_name} = {value}",
            extra_data=extra_data
        )


def log_api_call(logger: ApplicationLogger, 
                 endpoint: str, 
                 method: str = "GET",
                 metadata: Optional[LogMetadata] = None):
    """Decorator to log API calls."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            start_time = datetime.utcnow()
            try:
                result = func(*args, **kwargs)
                duration = (datetime.utcnow() - start_time).total_seconds() * 1000  # Convert to ms
                logger.info(
                    f"API call successful: {method} {endpoint}",
                    metadata=metadata,
                    extra_data={
                        "method": method,
                        "endpoint": endpoint,
                        "duration_ms": duration,
                        "status": "success"
                    }
                )
                return result
            except Exception as e:
                duration = (datetime.utcnow() - start_time).total_seconds() * 1000  # Convert to ms
                logger.error(
                    f"API call failed: {method} {endpoint}",
                    metadata=metadata,
                    extra_data={
                        "method": method,
                        "endpoint": endpoint,
                        "duration_ms": duration,
                        "status": "error",
                        "error": str(e)
                    }
                )
                raise
        return wrapper
    return decorator


# Global logger and monitor instances
app_logger = ApplicationLogger()
monitor = Monitor(app_logger)


# Example usage:
# 
# # Log a simple message
# app_logger.info("Application started")
#
# # Log with metadata
# metadata = LogMetadata(user_id="123", request_id="abc")
# app_logger.info("User performed action", metadata=metadata)
#
# # Log an exception
# try:
#     risky_operation()
# except Exception as e:
#     monitor.log_exception(e, "During risky operation", metadata)
#
# # Use the API call decorator
# @log_api_call(app_logger, "/todos", "POST", metadata)
# async def create_todo():
#     pass