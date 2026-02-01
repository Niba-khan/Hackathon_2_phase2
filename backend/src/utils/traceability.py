import json
import uuid
from datetime import datetime
from typing import List, Dict, Optional, Any
from pathlib import Path

class TraceabilityManager:
    """
    Manages traceability between specifications, plans, tasks, and implementation.
    Ensures that every implemented feature can be traced back to its original specification.
    """
    
    def __init__(self, traceability_file_path: str = "./traceability_matrix.json"):
        self.traceability_file_path = traceability_file_path
        self.traceability_records: List[Dict[str, Any]] = []
        self.load_traceability_records()
    
    def load_traceability_records(self) -> None:
        """Load existing traceability records from file."""
        try:
            if Path(self.traceability_file_path).exists():
                with open(self.traceability_file_path, 'r') as f:
                    self.traceability_records = json.load(f)
            else:
                # Initialize with empty list if file doesn't exist
                self.traceability_records = []
        except Exception as e:
            print(f"Error loading traceability records: {e}")
            self.traceability_records = []
    
    def save_traceability_records(self) -> None:
        """Save traceability records to file."""
        try:
            with open(self.traceability_file_path, 'w') as f:
                json.dump(self.traceability_records, f, indent=2, default=str)
        except Exception as e:
            print(f"Error saving traceability records: {e}")
    
    def create_spec_to_implementation_link(
        self, 
        spec_item_id: str, 
        implementation_component: str, 
        file_path: str,
        description: str = ""
    ) -> str:
        """
        Create a traceability link between a specification item and its implementation.
        
        Args:
            spec_item_id: ID of the specification requirement/user story
            implementation_component: Name of the implemented component (e.g., "UserService", "POST /auth/login")
            file_path: Path to the file containing the implementation
            description: Optional description of the implementation
            
        Returns:
            ID of the created traceability record
        """
        record_id = str(uuid.uuid4())
        record = {
            "id": record_id,
            "type": "spec_to_implementation",
            "source_id": spec_item_id,
            "target_component": implementation_component,
            "target_file": file_path,
            "description": description,
            "created_at": datetime.utcnow().isoformat(),
            "updated_at": datetime.utcnow().isoformat()
        }
        
        self.traceability_records.append(record)
        self.save_traceability_records()
        return record_id
    
    def create_plan_to_spec_link(
        self, 
        plan_item_id: str, 
        spec_requirement_id: str,
        description: str = ""
    ) -> str:
        """
        Create a traceability link between a plan item and its corresponding specification requirement.
        
        Args:
            plan_item_id: ID of the plan item/task
            spec_requirement_id: ID of the specification requirement
            description: Optional description of the relationship
            
        Returns:
            ID of the created traceability record
        """
        record_id = str(uuid.uuid4())
        record = {
            "id": record_id,
            "type": "plan_to_spec",
            "source_id": plan_item_id,
            "target_id": spec_requirement_id,
            "description": description,
            "created_at": datetime.utcnow().isoformat(),
            "updated_at": datetime.utcnow().isoformat()
        }
        
        self.traceability_records.append(record)
        self.save_traceability_records()
        return record_id
    
    def create_task_to_implementation_link(
        self,
        task_id: str,
        implementation_file: str,
        component_name: str,
        description: str = ""
    ) -> str:
        """
        Create a traceability link between a task and its implementation.
        
        Args:
            task_id: ID of the task from tasks.md
            implementation_file: Path to the file created/modified by the task
            component_name: Name of the component implemented
            description: Optional description of the implementation
            
        Returns:
            ID of the created traceability record
        """
        record_id = str(uuid.uuid4())
        record = {
            "id": record_id,
            "type": "task_to_implementation",
            "source_id": task_id,
            "target_file": implementation_file,
            "target_component": component_name,
            "description": description,
            "created_at": datetime.utcnow().isoformat(),
            "updated_at": datetime.utcnow().isoformat()
        }
        
        self.traceability_records.append(record)
        self.save_traceability_records()
        return record_id
    
    def get_traceability_by_source(self, source_id: str) -> List[Dict[str, Any]]:
        """Get all traceability records originating from a specific source."""
        return [record for record in self.traceability_records if record["source_id"] == source_id]
    
    def get_traceability_by_target(self, target_id: str) -> List[Dict[str, Any]]:
        """Get all traceability records pointing to a specific target."""
        return [
            record for record in self.traceability_records 
            if record.get("target_id") == target_id or 
               record.get("target_component") == target_id or
               record.get("target_file") == target_id
        ]
    
    def get_full_traceability_path(self, spec_id: str) -> Dict[str, Any]:
        """
        Get the full traceability path from specification to implementation.
        
        Args:
            spec_id: ID of the specification item
            
        Returns:
            Dictionary containing the traceability path
        """
        # Find all plan items linked to this spec
        plan_links = [r for r in self.traceability_records 
                     if r["type"] == "plan_to_spec" and r["target_id"] == spec_id]
        
        # For each plan item, find associated tasks
        tasks_links = []
        for plan_link in plan_links:
            plan_id = plan_link["source_id"]
            task_links = [r for r in self.traceability_records 
                         if r["type"] == "task_to_implementation" and 
                            r["source_id"].startswith(plan_id.split("-")[0])]  # Rough matching
            tasks_links.extend(task_links)
        
        # For each task, find implementations
        implementation_links = []
        for task_link in tasks_links:
            task_id = task_link["source_id"]
            impl_links = [r for r in self.traceability_records 
                         if r["type"] == "task_to_implementation" and r["source_id"] == task_id]
            implementation_links.extend(impl_links)
        
        return {
            "spec_id": spec_id,
            "linked_plans": plan_links,
            "linked_tasks": tasks_links,
            "linked_implementations": implementation_links
        }
    
    def validate_traceability_completeness(self) -> Dict[str, Any]:
        """
        Validate that all specifications have corresponding implementations.
        
        Returns:
            Dictionary with validation results
        """
        # This would contain more complex validation logic in a real implementation
        # For now, just returning a basic structure
        spec_links = [r for r in self.traceability_records if r["type"] == "plan_to_spec"]
        task_links = [r for r in self.traceability_records if r["type"] == "task_to_implementation"]
        
        return {
            "total_spec_links": len(spec_links),
            "total_task_links": len(task_links),
            "traceability_score": len(task_links) / max(len(spec_links), 1) * 100 if spec_links else 0,
            "validation_passed": len(spec_links) > 0 and len(task_links) > 0
        }
    
    def generate_traceability_report(self) -> str:
        """
        Generate a human-readable traceability report.
        
        Returns:
            Formatted traceability report as a string
        """
        report_lines = [
            "# Traceability Report",
            f"Generated: {datetime.utcnow().isoformat()}",
            "",
            "## Summary",
            f"- Total traceability records: {len(self.traceability_records)}",
        ]
        
        # Count by type
        by_type = {}
        for record in self.traceability_records:
            record_type = record["type"]
            by_type[record_type] = by_type.get(record_type, 0) + 1
        
        for record_type, count in by_type.items():
            report_lines.append(f"- {record_type}: {count}")
        
        report_lines.extend([
            "",
            "## Detailed Records",
            "| ID | Type | Source | Target | Created |",
            "|----|------|--------|--------|---------|"
        ])
        
        for record in self.traceability_records:
            source = record["source_id"]
            target = record.get("target_id") or record.get("target_component") or record.get("target_file", "N/A")
            report_lines.append(f"| {record['id'][:8]}... | {record['type']} | {source} | {target} | {record['created_at']} |")
        
        return "\n".join(report_lines)

# Global instance of the traceability manager
traceability_manager = TraceabilityManager()

# Convenience functions for common traceability operations
def link_spec_to_implementation(spec_id: str, component: str, file_path: str, description: str = "") -> str:
    """Link a specification item to its implementation."""
    record_id = traceability_manager.create_spec_to_implementation_link(spec_id, component, file_path, description)
    print(f"[TRACEABILITY] Linked spec '{spec_id}' to implementation '{component}' in {file_path}")
    return record_id

def link_plan_to_spec(plan_id: str, spec_id: str, description: str = "") -> str:
    """Link a plan item to its specification requirement."""
    record_id = traceability_manager.create_plan_to_spec_link(plan_id, spec_id, description)
    print(f"[TRACEABILITY] Linked plan '{plan_id}' to spec '{spec_id}'")
    return record_id

def link_task_to_implementation(task_id: str, file_path: str, component: str, description: str = "") -> str:
    """Link a task to its implementation."""
    record_id = traceability_manager.create_task_to_implementation_link(task_id, file_path, component, description)
    print(f"[TRACEABILITY] Linked task '{task_id}' to implementation of '{component}' in {file_path}")
    return record_id

def get_traceability_for_spec(spec_id: str) -> Dict[str, Any]:
    """Get the full traceability path for a specification item."""
    return traceability_manager.get_full_traceability_path(spec_id)

def validate_implementation_traceability() -> Dict[str, Any]:
    """Validate that implementations are properly traced to specifications."""
    return traceability_manager.validate_traceability_completeness()

def generate_traceability_report() -> str:
    """Generate a traceability report."""
    return traceability_manager.generate_traceability_report()