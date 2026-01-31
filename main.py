from fastapi import FastAPI
from datetime import datetime

app = FastAPI()

# We can simulate a version number here
VERSION = "1.2.0"
DEPLOY_TIME = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@app.get("/")
def read_root():
    return {
        "message": "Jabiru Labs: CI/CD Pipeline is LIVE!",
        "version": VERSION,
        "deployed_at": DEPLOY_TIME,
        "status": "Success"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "container": "docker-optimized"}