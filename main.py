from fastapi import FastAPI
from routes import router as task_router


# Create FastAPI instance
app = FastAPI(
    title="Task Manager API",
    description="A simple REST API to manage tasks (create, read, update, delete).",
    version="1.0.0"
)

app = FastAPI()

# Root route
@app.get("/")
def root():
    return {"message": "Welcome to Task Manager API"}

# Include task routes
app.include_router(task_router)

# Register routes
app.include_router(task_router, prefix="/api", tags=["Tasks"])
