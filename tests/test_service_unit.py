import pytest
from fastapi import HTTPException
from app.services.task_service import TaskService
from app.schemas.task import TaskCreate, TaskUpdate

@pytest.mark.asyncio
async def test_service_create_and_list(session_maker):
    async with session_maker() as session:
        svc = TaskService(session)
        t = await svc.create(TaskCreate(title="svc"))
        items = await svc.list(status_=None, q="svc", limit=10, offset=0)
        assert any(x.id == t.id for x in items)

@pytest.mark.asyncio
async def test_service_not_found_paths(session_maker):
    async with session_maker() as session:
        svc = TaskService(session)
        bad = "00000000-0000-0000-0000-000000000000"
        with pytest.raises(HTTPException):  # get 404
            await svc.get(bad)
        with pytest.raises(HTTPException):  # update 404
            await svc.update(bad, TaskUpdate(title="x"))
        with pytest.raises(HTTPException):  # delete 404
            await svc.delete(bad)
