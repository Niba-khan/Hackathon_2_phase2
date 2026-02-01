import json
import uuid
from datetime import datetime
from typing import List, Dict, Optional, Any
from dataclasses import dataclass, asdict
from pathlib import Path

@dataclass
class WorkflowStep:
    """Represents a single step in the workflow."""
    id: str
    name: str
    status: str  # 'pending', 'in-progress', 'completed', 'failed'
    timestamp: datetime
    details: Optional[Dict[str, Any]] = None

@dataclass
class WorkflowTrace:
    """Represents a complete workflow trace."""
    id: str
    feature: str
    stage: str  # 'spec', 'plan', 'tasks', 'implement', 'review'
    steps: List[WorkflowStep]
    created_at: datetime
    updated_at: datetime

class WorkflowTracker:
    """Tracks workflow execution and maintains traceability."""
    
    def __init__(self, trace_file_path: str = "./workflow_traces.json"):
        self.trace_file_path = trace_file_path
        self.traces: List[WorkflowTrace] = []
        self.load_traces()
    
    def load_traces(self) -> None:
        """Load existing traces from file."""
        try:
            if Path(self.trace_file_path).exists():
                with open(self.trace_file_path, 'r') as f:
                    data = json.load(f)
                    
                for trace_data in data:
                    steps = []
                    for step_data in trace_data.get('steps', []):
                        step = WorkflowStep(
                            id=step_data['id'],
                            name=step_data['name'],
                            status=step_data['status'],
                            timestamp=datetime.fromisoformat(step_data['timestamp']),
                            details=step_data.get('details')
                        )
                        steps.append(step)
                    
                    trace = WorkflowTrace(
                        id=trace_data['id'],
                        feature=trace_data['feature'],
                        stage=trace_data['stage'],
                        steps=steps,
                        created_at=datetime.fromisoformat(trace_data['created_at']),
                        updated_at=datetime.fromisoformat(trace_data['updated_at'])
                    )
                    self.traces.append(trace)
        except Exception as e:
            print(f"Error loading workflow traces: {e}")
            # Initialize with empty list if file doesn't exist or is corrupted
            self.traces = []
    
    def save_traces(self) -> None:
        """Save traces to file."""
        try:
            # Convert traces to dictionaries for JSON serialization
            traces_data = []
            for trace in self.traces:
                trace_dict = {
                    'id': trace.id,
                    'feature': trace.feature,
                    'stage': trace.stage,
                    'steps': [
                        {
                            'id': step.id,
                            'name': step.name,
                            'status': step.status,
                            'timestamp': step.timestamp.isoformat(),
                            'details': step.details
                        }
                        for step in trace.steps
                    ],
                    'created_at': trace.created_at.isoformat(),
                    'updated_at': trace.updated_at.isoformat()
                }
                traces_data.append(trace_dict)
            
            with open(self.trace_file_path, 'w') as f:
                json.dump(traces_data, f, indent=2)
        except Exception as e:
            print(f"Error saving workflow traces: {e}")
    
    def create_trace(self, feature: str, stage: str) -> str:
        """Create a new workflow trace."""
        trace_id = str(uuid.uuid4())
        new_trace = WorkflowTrace(
            id=trace_id,
            feature=feature,
            stage=stage,
            steps=[],
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        
        self.traces.append(new_trace)
        self.save_traces()
        return trace_id
    
    def add_step(self, trace_id: str, step_name: str, details: Optional[Dict[str, Any]] = None) -> bool:
        """Add a step to an existing trace."""
        trace = next((t for t in self.traces if t.id == trace_id), None)
        if not trace:
            print(f"Trace with ID {trace_id} not found")
            return False
        
        step = WorkflowStep(
            id=str(uuid.uuid4()),
            name=step_name,
            status='pending',
            timestamp=datetime.utcnow(),
            details=details
        )
        
        trace.steps.append(step)
        trace.updated_at = datetime.utcnow()
        self.save_traces()
        return True
    
    def update_step_status(self, trace_id: str, step_id: str, status: str) -> bool:
        """Update the status of a step."""
        trace = next((t for t in self.traces if t.id == trace_id), None)
        if not trace:
            print(f"Trace with ID {trace_id} not found")
            return False
        
        step = next((s for s in trace.steps if s.id == step_id), None)
        if not step:
            print(f"Step with ID {step_id} not found in trace {trace_id}")
            return False
        
        step.status = status
        step.timestamp = datetime.utcnow()
        trace.updated_at = datetime.utcnow()
        self.save_traces()
        return True
    
    def get_trace(self, trace_id: str) -> Optional[WorkflowTrace]:
        """Get a specific trace."""
        return next((t for t in self.traces if t.id == trace_id), None)
    
    def get_traces_by_feature(self, feature: str) -> List[WorkflowTrace]:
        """Get all traces for a specific feature."""
        return [t for t in self.traces if t.feature == feature]
    
    def get_traces_by_stage(self, stage: str) -> List[WorkflowTrace]:
        """Get all traces for a specific stage."""
        return [t for t in self.traces if t.stage == stage]
    
    def get_all_traces(self) -> List[WorkflowTrace]:
        """Get all traces."""
        return self.traces[:]
    
    def is_workflow_complete(self, trace_id: str) -> bool:
        """Check if a workflow is complete."""
        trace = next((t for t in self.traces if t.id == trace_id), None)
        if not trace:
            return False
        
        # Check if all steps are completed or failed
        return all(step.status in ['completed', 'failed'] for step in trace.steps)
    
    def get_workflow_completion(self, trace_id: str) -> float:
        """Get workflow completion percentage."""
        trace = next((t for t in self.traces if t.id == trace_id), None)
        if not trace or len(trace.steps) == 0:
            return 0.0
        
        completed_steps = sum(1 for step in trace.steps if step.status == 'completed')
        return round((completed_steps / len(trace.steps)) * 100, 2)

# Create a global instance of the workflow tracker
workflow_tracker = WorkflowTracker()

# Convenience functions for common workflow operations
def start_workflow(feature: str, stage: str) -> str:
    """Start a new workflow trace."""
    return workflow_tracker.create_trace(feature, stage)

def add_workflow_step(trace_id: str, step_name: str, details: Optional[Dict[str, Any]] = None) -> bool:
    """Add a step to a workflow trace."""
    success = workflow_tracker.add_step(trace_id, step_name, details)
    if success:
        trace = workflow_tracker.get_trace(trace_id)
        if trace:
            print(f"[WORKFLOW] Step '{step_name}' added to {trace.feature} ({trace.stage})")
    return success

def complete_workflow_step(trace_id: str, step_id: str) -> bool:
    """Mark a workflow step as completed."""
    success = workflow_tracker.update_step_status(trace_id, step_id, 'completed')
    if success:
        trace = workflow_tracker.get_trace(trace_id)
        step = next((s for s in trace.steps if s.id == step_id), None) if trace else None
        if trace and step:
            print(f"[WORKFLOW] Step '{step.name}' completed in {trace.feature} ({trace.stage})")
    return success

def fail_workflow_step(trace_id: str, step_id: str) -> bool:
    """Mark a workflow step as failed."""
    success = workflow_tracker.update_step_status(trace_id, step_id, 'failed')
    if success:
        trace = workflow_tracker.get_trace(trace_id)
        step = next((s for s in trace.steps if s.id == step_id), None) if trace else None
        if trace and step:
            print(f"[WORKFLOW] Step '{step.name}' failed in {trace.feature} ({trace.stage})")
    return success