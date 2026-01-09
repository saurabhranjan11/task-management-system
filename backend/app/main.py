from fastapi import FastAPI
from app.database import Base, engine
from app.routers import auth_router, user_router, task_router, admin_router

# 1️⃣ Create FastAPI app FIRST
app = FastAPI(title="Task Management System")

# 2️⃣ Create DB tables
Base.metadata.create_all(bind=engine)

# 3️⃣ Register routers
app.include_router(auth_router)
app.include_router(user_router)
app.include_router(task_router)
app.include_router(admin_router)

# 4️⃣ Root endpoint
@app.get("/")
def root():
    return {"message": "Task Management System API is running"}
