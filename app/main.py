from fastapi import FastAPI

app = FastAPI(
    title = "Telecom Support Assistant",
    description=(
        "A multilingual AI assistant for telecom "
        "billing, data, and package support."
    ),
    version="0.1.0",
)

@app.get("/")
def root():
    return {
        "message": "Welcome to Telecom Support Assistant",
        "support_languages":[
            "English",
            "Sinhala",
            "Singlish",
        ],
        "status": "running",
    }
    
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Telecom Support Assistant",
        "Version": "0.1.1",
    }