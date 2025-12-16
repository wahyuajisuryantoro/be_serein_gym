from fastapi import FastAPI
app = FastAPI(
    title="Serein Gym API",
    description="Backend API untuk aplikasi Serein Gym",
    version="1.0.0"
)

# Root Endpoint
@app.get("/")
def read_root():
    return{
        "message": "Welcom to Serein Gym API",
        "status":"running",
        "version":"1.0.0"
    }

@app.get("/health")
def health_check():
    return {
        "status": "OK"
    }