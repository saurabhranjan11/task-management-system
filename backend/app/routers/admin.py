from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.core.security import get_current_admin
from app.models.user import User
from app.models.task import Task
from app.schemas.user import UserRole   # ✅ IMPORTANT

router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)

# GET ALL USERS (ADMIN ONLY)
@router.get("/users")
def get_all_users(
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin)
):
    return db.query(User).all()


# GET ALL TASKS (ADMIN ONLY)
@router.get("/tasks")
def get_all_tasks(
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin)
):
    return db.query(Task).all()


# DELETE TASK
@router.delete("/tasks/{task_id}", status_code=status.HTTP_200_OK)
def admin_delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin)
):
    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    db.delete(task)
    db.commit()

    return {"message": "Task deleted by admin"}


# UPDATE TASK STATUS
@router.put("/tasks/{task_id}/status")
def admin_update_task_status(
    task_id: int,
    status: str,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin)
):
    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    task.status = status
    db.commit()
    db.refresh(task)

    return {
        "message": "Task status updated by admin",
        "task_id": task.id,
        "new_status": task.status
    }


# ✅ PROMOTE USER TO ADMIN
@router.put("/users/{user_id}/promote", status_code=status.HTTP_200_OK)
def promote_user_to_admin(
    user_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin)
):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if user.id == admin.id:
        raise HTTPException(
            status_code=400,
            detail="Admin cannot promote himself"
        )

    if user.role == UserRole.ADMIN.value:
        raise HTTPException(
            status_code=400,
            detail="User is already an admin"
        )

    user.role = UserRole.ADMIN.value
    db.commit()

    return {
        "message": f"User {user.email} promoted to ADMIN"
    }
