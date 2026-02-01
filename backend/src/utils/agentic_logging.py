import logging
from logging.handlers import RotatingFileHandler
import sys
from pathlib import Path
from datetime import datetime
import json
from typing import Dict, Any, Optional

# Create logs directory if it doesn't exist
logs_dir = Path("logs")
logs_dir.mkdir(exist_ok=True)

def setup_agentic_logger(name: str = "agentic_dev_stack", log_level: int = logging.INFO) -> logging.Logger:
    """
    Set up a logger specifically for the agentic development workflow.
    
    Args:
        name: Name of the logger
        log_level: Logging level (default: INFO)
        
    Returns:
        Configured logger instance
    """
    # Create a custom logger
    logger = logging.getLogger(name)
    logger.setLevel(log_level)
    
    # Prevent adding handlers multiple times
    if logger.handlers:
        return logger
    
    # Create handlers
    c_handler = logging.StreamHandler(sys.stdout)  # Console handler
    f_handler = RotatingFileHandler(               # File handler with rotation
        f"logs/{name}.log", 
        maxBytes=10*1024*1024,  # 10MB
        backupCount=5
    )
    
    # Set levels
    c_handler.setLevel(logging.INFO)
    f_handler.setLevel(logging.DEBUG)
    
    # Create formatters and add to handlers
    c_format = logging.Formatter('%(name)s - %(levelname)s - %(message)s')
    f_format = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s'
    )
    
    c_handler.setFormatter(c_format)
    f_handler.setFormatter(f_format)
    
    # Add handlers to the logger
    logger.addHandler(c_handler)
    logger.addHandler(f_handler)
    
    return logger

# Initialize the main agentic logger
logger = setup_agentic_logger()

def log_spec_event(message: str, spec_details: Optional[Dict[str, Any]] = None) -> None:
    """
    Log an event related to the specification phase.
    
    Args:
        message: Log message
        spec_details: Optional details about the specification
    """
    log_entry = {
        "event": "spec",
        "message": message,
        "timestamp": datetime.utcnow().isoformat(),
        "details": spec_details or {}
    }
    logger.info(json.dumps(log_entry))

def log_plan_event(message: str, plan_details: Optional[Dict[str, Any]] = None) -> None:
    """
    Log an event related to the planning phase.
    
    Args:
        message: Log message
        plan_details: Optional details about the plan
    """
    log_entry = {
        "event": "plan",
        "message": message,
        "timestamp": datetime.utcnow().isoformat(),
        "details": plan_details or {}
    }
    logger.info(json.dumps(log_entry))

def log_task_event(message: str, task_details: Optional[Dict[str, Any]] = None) -> None:
    """
    Log an event related to the task execution phase.
    
    Args:
        message: Log message
        task_details: Optional details about the task
    """
    log_entry = {
        "event": "task",
        "message": message,
        "timestamp": datetime.utcnow().isoformat(),
        "details": task_details or {}
    }
    logger.info(json.dumps(log_entry))

def log_implementation_event(message: str, impl_details: Optional[Dict[str, Any]] = None) -> None:
    """
    Log an event related to the implementation phase.
    
    Args:
        message: Log message
        impl_details: Optional details about the implementation
    """
    log_entry = {
        "event": "implementation",
        "message": message,
        "timestamp": datetime.utcnow().isoformat(),
        "details": impl_details or {}
    }
    logger.info(json.dumps(log_entry))

def log_workflow_step(start_time: datetime, step_name: str, status: str = "completed", details: Optional[Dict[str, Any]] = None) -> None:
    """
    Log a workflow step with timing information.
    
    Args:
        start_time: When the step started
        step_name: Name of the workflow step
        status: Status of the step (completed, failed, etc.)
        details: Additional details about the step
    """
    duration = datetime.utcnow() - start_time
    log_entry = {
        "event": "workflow_step",
        "step": step_name,
        "status": status,
        "duration_ms": duration.total_seconds() * 1000,
        "timestamp": datetime.utcnow().isoformat(),
        "details": details or {}
    }
    logger.info(json.dumps(log_entry))

def log_agentic_decision(decision_point: str, options_considered: list, chosen_option: str, rationale: str) -> None:
    """
    Log an agentic decision with the options considered and rationale.
    
    Args:
        decision_point: What decision was being made
        options_considered: List of options that were considered
        chosen_option: Which option was selected
        rationale: Why the option was chosen
    """
    log_entry = {
        "event": "agentic_decision",
        "decision_point": decision_point,
        "options_considered": options_considered,
        "chosen_option": chosen_option,
        "rationale": rationale,
        "timestamp": datetime.utcnow().isoformat()
    }
    logger.info(json.dumps(log_entry))

def log_feature_trace(feature_name: str, phase: str, status: str, details: Optional[Dict[str, Any]] = None) -> None:
    """
    Log a feature trace through the agentic workflow phases.
    
    Args:
        feature_name: Name of the feature being traced
        phase: Current phase (spec, plan, tasks, implement)
        status: Status in this phase
        details: Additional details about the feature state
    """
    log_entry = {
        "event": "feature_trace",
        "feature": feature_name,
        "phase": phase,
        "status": status,
        "timestamp": datetime.utcnow().isoformat(),
        "details": details or {}
    }
    logger.info(json.dumps(log_entry))

# Convenience functions for common logging scenarios
def log_start_phase(feature_name: str, phase: str) -> datetime:
    """
    Log the start of a phase and return the start time for duration calculation.
    
    Args:
        feature_name: Name of the feature
        phase: Phase that's starting (spec, plan, tasks, implement)
        
    Returns:
        Start time for calculating duration later
    """
    start_time = datetime.utcnow()
    log_feature_trace(feature_name, phase, "started")
    return start_time

def log_end_phase(feature_name: str, phase: str, start_time: datetime, status: str = "completed", details: Optional[Dict[str, Any]] = None) -> None:
    """
    Log the end of a phase with duration information.
    
    Args:
        feature_name: Name of the feature
        phase: Phase that's ending
        start_time: When the phase started (for duration calc)
        status: Status (completed, failed, etc.)
        details: Additional details
    """
    duration = datetime.utcnow() - start_time
    log_entry = {
        "event": "phase_end",
        "feature": feature_name,
        "phase": phase,
        "status": status,
        "duration_ms": duration.total_seconds() * 1000,
        "timestamp": datetime.utcnow().isoformat(),
        "details": details or {}
    }
    logger.info(json.dumps(log_entry))

# Create a global logger instance for the agentic workflow
agentic_logger = setup_agentic_logger("agentic_workflow")

# Export commonly used functions
__all__ = [
    "logger",
    "agentic_logger",
    "log_spec_event",
    "log_plan_event", 
    "log_task_event",
    "log_implementation_event",
    "log_workflow_step",
    "log_agentic_decision",
    "log_feature_trace",
    "log_start_phase",
    "log_end_phase"
]