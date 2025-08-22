from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.task_repo import TaskRepository
from app.schemas.task import TaskCreate, TaskUpdate
from app.models.task import Task, TaskStatus

class TaskService:
    def __init__(self, session: AsyncSession):
        self.repo = TaskRepository(session)

    async def create(self, payload: TaskCreate) -> Task:
        return await self.repo.create(title=payload.title, description=payload.description)

    async def get(self, task_id: str) -> Task:
        task = await self.repo.get(task_id)
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="task_not_found")
        return task

    async def list(self, *, status_: TaskStatus | None, q: str | None, limit: int, offset: int):
        return await self.repo.list(status=status_, q=q, limit=limit, offset=offset)

    async def update(self, task_id: str, payload: TaskUpdate) -> Task:
        task = await self.repo.get(task_id)
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="task_not_found")
        return await self.repo.update(task, title=payload.title, description=payload.description, status=payload.status)

    async def delete(self, task_id: str) -> None:
        task = await self.repo.get(task_id)
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="task_not_found")
        await self.repo.delete(task)
