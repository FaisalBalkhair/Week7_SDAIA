from fastapi import APIRouter, Query, HTTPException, Depends
from typing import Annotated
from schemas.models import TaskCreate, Task
from pydantic import BaseModel
from db import get_session
from sqlmodel import Session, select
import json
import os

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/")
async def get_tasks(
    status: Annotated[str | None, Query(description="Filter by status")] = None,
    priority: Annotated[str | None, Query(description="Filter by priority")] = None,
    assigned_to: Annotated[int | None, Query(description="Filter by assigned user ID")] = None,
    session: Session = Depends(get_session)
):
    query = select(Task)
    if status:
        query = query.where(Task.status == status)
    if priority:
        query = query.where(Task.priority == priority)
    if assigned_to:
        query = query.where(Task.assigned_to == assigned_to)

    tasks = session.exec(query).all()
    return [
        {
            "id": t.id,
            "title": t.title,
            "description": t.description,
            "priority": t.priority,
            "status": t.status,
            "assigned_to": t.assigned_to,
        }
        for t in tasks
    ]


@router.post("/")
async def create_task(task: TaskCreate, session: Session = Depends(get_session)):
    db_task = Task(
        title=task.title,
        description=task.description,
        priority=task.priority,
        status=task.status,
        assigned_to=task.assigned_to,
    )
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return {
        "id": db_task.id,
        "title": db_task.title,
        "description": db_task.description,
        "priority": db_task.priority,
        "status": db_task.status,
        "assigned_to": db_task.assigned_to,
    }


@router.patch("/{task_id}/status")
async def update_task_status(task_id: int, status_update: str, session: Session = Depends(get_session)):
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task.status = status_update
    session.add(task)
    session.commit()
    session.refresh(task)
    return {
        "id": task.id,
        "title": task.title,
        "status": task.status,
        "assigned_to": task.assigned_to,
    }


@router.delete("/{task_id}")
async def delete_task(task_id: int, session: Session = Depends(get_session)):
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    session.delete(task)
    session.commit()
    return {"message": "Task deleted successfully", "task": {"id": task.id, "title": task.title}}


