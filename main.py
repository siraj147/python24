from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()


# Allow CORS so React (localhost:3000) can send requests to FastAPI (localhost:8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React frontend origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI is working!"}

@app.post("/welcome")
async def receive_employee(request: Request):
    data = await request.json()
    print("✅ Received employee data:", data)
    return {"message": "Employee data received successfully!"}

