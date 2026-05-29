from fastapi import FastAPI

# 1. Initialize the FastAPI app
app = FastAPI()

# 2. Define a GET endpoint at the root URL
@app.get("/")
async def root():
    return {"message": "Hello Satish Here whats up?"}


