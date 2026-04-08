import uvicorn
from fastapi import FastAPI
import sys
import os


sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from env import LabEnv
from models import LabAction

app = FastAPI()

# Create a global instance of your environment for the server to use
lab_environment = LabEnv()

@app.get("/")
def ping():
    return {"status": "ok", "message": "Lab Logistics Environment is running"}

# The grader hits this endpoint to start the simulation
@app.post("/reset")
def reset_endpoint():
    obs = lab_environment.reset()
    return obs

# The grader hits this endpoint to take actions
@app.post("/step")
def step_endpoint(action: LabAction):
    obs, reward, done, info = lab_environment.step(action)
    # OpenEnv spec usually expects this structure
    return {"observation": obs, "reward": reward, "done": done, "info": info}

# The grader hits this endpoint to check the current state
@app.get("/state")
def state_endpoint():
    return lab_environment.state()

def main():
    uvicorn.run("server.app:app", host="0.0.0.0", port=7860)

if __name__ == "__main__":
    main()