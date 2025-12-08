from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(title="DevOps Lab App")

@app.get("/")
async def root():
    return JSONResponse({"message": "Hello from DevOps Labs!", "status": "running"})

@app.get("/health")
async def health_check():
    return JSONResponse({"status": "healthy"})

@app.post("/api/data")
async def receive_data(data: dict):
    return JSONResponse({"received": data, "processed": True})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
