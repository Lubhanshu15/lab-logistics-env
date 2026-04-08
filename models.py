from pydantic import BaseModel, Field
from typing import List, Optional, Dict

class LabAction(BaseModel):
    command: str = Field(..., description="'search_inventory', 'check_student_profile', 'assign_item', or 'recommend_alternative'")
    target_id: str = Field(..., description="The component ID or student ID")
    assignee_id: Optional[str] = Field(None, description="Student ID if assigning an item")
    notes: Optional[str] = Field(None, description="Reasoning for the action")

class LabObservation(BaseModel):
    logs: str
    active_conflicts: List[Dict]
    inventory_snapshot: Dict[str, int]