from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from langgraph_agent import agent

app = FastAPI()

# ✅ Allow frontend to talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React app
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "Backend is running successfully"}

@app.post("/")
def log_interaction(data: dict):
    result = agent.invoke(data)
    return result
