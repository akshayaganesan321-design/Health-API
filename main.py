from fastapi import FastAPI

app = FastAPI(
    title="Health API",
    description="A simple Health API using FastAPI",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to the FastAPI Application!"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

@app.get("/about")
def about():
    return {
        "application": "Health API",
        "version": "1.0.0",
        "developer": "Python"
    }