import uvicorn
from fastapi import FastAPI
import sys
import os


sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

app = FastAPI()

@app.get("/")
def ping():
    return {"status": "ok", "message": "Lab Logistics Environment is running"}

def main():
    uvicorn.run("server.app:app", host="0.0.0.0", port=7860)

if __name__ == "__main__":
    main()