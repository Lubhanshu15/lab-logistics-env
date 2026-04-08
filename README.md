license: mit
title: Lubhanshu's project
sdk: docker
emoji: ⚡
colorFrom: red
colorTo: red
short_description: Hiii i am here to with my innovation...
Lab Logistics DSS (Decision Support System)
An OpenEnv Submission for Agentic Resource Management

Environment Description & Motivation
In university engineering departments, managing lab components (sensors, microcontrollers, batteries) is a manual bottleneck. Requests pile up, inventory is tracked on paper, and human lab assistants must manually adjudicate conflicts when multiple students need the same scarce resource.

Lab Logistics DSS is a real-world OpenEnv simulation that tests an AI Agent's ability to act as an autonomous Lab Manager. It goes beyond simple data retrieval by testing Resource Contention and Substitution. The agent must retrieve student context (e.g., academic year, project deadlines), prioritize allocations, and successfully negotiate alternatives to resolve conflicts.

Action & Observation Spaces
The environment utilizes strictly typed Pydantic models to ensure the agent operates within the bounds of a real-world API.

Observation Space (LabObservation)
The agent receives a holistic snapshot of the lab's current state after every step:

logs (str): The system's response to the agent's previous action (e.g., student profile data, error messages).
active_conflicts (List[Dict]): A queue of pending student requests that need resolution.
inventory_snapshot (Dict[str, int]): Real-time stock levels of lab components.
Action Space (LabAction)
command (str): The specific API call (search_inventory, check_student_profile, assign_item, recommend_alternative).
target_id (str): The component ID (e.g., 'BAT-LIPO') or student ID (e.g., 'S404').
assignee_id (Optional[str]): The student receiving the item (used during assignment).
notes (Optional[str]): A required field for the agent to log its reasoning for human review.
Tasks & Difficulty
The environment features a progressive difficulty curve designed to test frontier models.

Task ID	Difficulty	Description	Success Criteria (Reward)
easy_lookup	Easy	Identify a student's profile and project requirements.	Partial reward (0.0 - 0.3) for successfully querying the database.
medium_assignment	Medium	Assign an in-stock item to a student and log the transaction.	Partial reward (0.4 - 0.7) for a valid database state mutation.
hard_conflict_resolution	Hard	Two students request the last item. Agent must prioritize the final-year student's thesis over the first-year's hobby project, and offer an alternative component to the first-year student.	Full reward (1.0) given only if the priority assignment and the substitution are both successfully executed.
Setup & Usage Instructions
This environment is fully containerized and deploys as a Hugging Face Space.

Run via Docker
To run the environment locally:

# Build the image
docker build -t lab-logistics-env .

# Run the container
docker run -p 7860:7860 lab-logistics-env