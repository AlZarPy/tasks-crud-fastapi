from typing import Sequence, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.task import Task, TaskStatus

class TaskRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, *, title: str, description: str | None) -> Task:
        obj = Task(title=title, description=description)
        self.session.add(obj)
        await self.session.flush()
        await self.session.commit()
        await self.session.refresh(obj)
        return obj

    async def get(self, task_id: str) -> Task | None:
        res = await self.session.execute(select(Task).where(Task.id == task_id))
        return res.scalar_one_or_none()

    async def list(
        self, *, status: Optional[TaskStatus] = None, q: Optional[str] = None, limit: int = 50, offset: int = 0
    ) -> Sequence[Task]:
        stmt = select(Task).order_by(Task.created_at.desc()).limit(limit).offset(offset)
        if status:
            stmt = stmt.where(Task.status == status)
        if q:
            stmt = stmt.where(Task.title.ilike(f"%{q}%"))
        res = await self.session.execute(stmt)
        return list(res.scalars())

    async def update(
        self,
        obj: Task,
        *,
        title: str | None = None,
        description: str | None = None,
        status: TaskStatus | None = None,
    ) -> Task:
        if title is not None:
            obj.title = title
        if description is not None:
            obj.description = description
        if status is not None:
            obj.status = status
        await self.session.flush()
        await self.session.commit()
        await self.session.refresh(obj)
        return obj

    async def delete(self, obj: Task) -> None:
        await self.session.delete(obj)
        await self.session.commit()
