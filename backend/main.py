from fastapi import FastAPI

app = FastAPI(
    title="CloudForge",
    description="Self-Service Private Cloud Provisioning Platform",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to CloudForge",
        "status": "Online"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}