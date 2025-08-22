from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated
from app.db import get_session
from app.schemas.task import TaskCreate, TaskUpdate, TaskOut
from app.models.task import TaskStatus
from app.services.task_service import TaskService

router = APIRouter(prefix="/tasks", tags=["tasks"])

SessionDep = Annotated[AsyncSession, Depends(get_session)]

@router.post("", response_model=TaskOut, status_code=status.HTTP_201_CREATED)
async def create_task(payload: TaskCreate, session: SessionDep):
    return await TaskService(session).create(payload)

@router.get("/{task_id}", response_model=TaskOut)
async def get_task(task_id: str, session: SessionDep):
    return await TaskService(session).get(task_id)

@router.get("", response_model=list[TaskOut])
async def list_tasks(
    session: SessionDep,
    status: TaskStatus | None = Query(default=None),
    q: str | None = Query(default=None, min_length=1),
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
):
    return await TaskService(session).list(status_=status, q=q, limit=limit, offset=offset)

@router.patch("/{task_id}", response_model=TaskOut)
async def update_task(task_id: str, payload: TaskUpdate, session: SessionDep):
    return await TaskService(session).update(task_id, payload)

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: str, session: SessionDep):
    await TaskService(session).delete(task_id)
