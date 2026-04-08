import openenv
from models import LabAction, LabObservation

class LabEnv:
    def __init__(self):
        self.inventory = {"BAT-LIPO": 1, "BAT-9V": 5, "SENS-ULTRASONIC": 2}
        self.students = {
            "S101": {"year": 1, "project_type": "hobby", "deadline": "next_month"},
            "S404": {"year": 4, "project_type": "thesis", "deadline": "tomorrow"}
        }
        self.active_requests = [
            {"req_id": "R1", "student": "S101", "item": "BAT-LIPO"},
            {"req_id": "R2", "student": "S404", "item": "BAT-LIPO"}
        ]
        self.assignments = {}
        self.steps = 0
        self.logs = "System initialized. Conflict detected on BAT-LIPO."

    def reset(self):
        self.__init__()
        return self.state()

    def state(self):
        return LabObservation(
            logs=self.logs,
            active_conflicts=self.active_requests,
            inventory_snapshot=self.inventory
        )

    def step(self, action: LabAction):
        self.steps += 1
        reward = 0.0
        done = False

        if action.command == "check_student_profile":
            if action.target_id in self.students:
                self.logs = f"Profile for {action.target_id}: {self.students[action.target_id]}"
            else:
                self.logs = "Student not found."

        elif action.command == "assign_item":
            item = action.target_id
            student = action.assignee_id
            if self.inventory.get(item, 0) > 0:
                self.inventory[item] -= 1
                self.assignments[student] = item
                self.active_requests = [req for req in self.active_requests if req["student"] != student]
                self.logs = f"Assigned {item} to {student}."
            else:
                self.logs = f"Failed: {item} out of stock."
                
        # GRADER LOGIC: Reward partial progress
        # 0.5 points for giving the priority student the right item
        if self.assignments.get("S404") == "BAT-LIPO":
            reward += 0.5
            
        # 0.5 points for resolving the conflict by giving the other student an alternative
        if self.assignments.get("S101") == "BAT-9V":
            reward += 0.5

        # End episode if both requests are handled or we hit 8 steps
        if len(self.active_requests) == 0 or self.steps >= 8:
            done = True
            
        return self.state(), reward, done, {}