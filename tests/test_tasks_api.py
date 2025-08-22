import pytest

@pytest.mark.asyncio
async def test_create_get_update_delete_task_flow(client):
    # Create
    r = await client.post("/tasks", json={"title": "First", "description": "desc"})
    assert r.status_code == 201
    created = r.json()
    task_id = created["id"]
    assert created["title"] == "First"
    assert created["status"] == "created"

    # Get
    r = await client.get(f"/tasks/{task_id}")
    assert r.status_code == 200
    assert r.json()["id"] == task_id

    # List (filter by q)
    r = await client.get("/tasks", params={"q": "Fir"})
    assert r.status_code == 200
    data = r.json()
    assert len(data) == 1 and data[0]["id"] == task_id

    # Update title & status
    r = await client.patch(f"/tasks/{task_id}", json={"title": "Renamed", "status": "in_progress"})
    assert r.status_code == 200
    upd = r.json()
    assert upd["title"] == "Renamed"
    assert upd["status"] == "in_progress"

    # Delete
    r = await client.delete(f"/tasks/{task_id}")
    assert r.status_code == 204

    # 404 after delete
    r = await client.get(f"/tasks/{task_id}")
    assert r.status_code == 404
