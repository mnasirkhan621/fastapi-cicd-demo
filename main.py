from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "CI/CD Pipeline is Working!"}

@app.get("/status")
def get_status():
    return {"status": "Online", "version": "1.0.0"}