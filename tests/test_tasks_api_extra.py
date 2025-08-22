import pytest

@pytest.mark.asyncio
async def test_list_filters_and_pagination(client):
    # создаём 3 задачи
    ids = []
    for t in ("Alpha", "Beta", "Gamma"):
        r = await client.post("/tasks", json={"title": t})
        assert r.status_code == 201
        ids.append(r.json()["id"])

    # меняем статус одной
    r = await client.patch(f"/tasks/{ids[1]}", json={"status": "in_progress"})
    assert r.status_code == 200 and r.json()["status"] == "in_progress"

    # фильтр по статусу
    r = await client.get("/tasks", params={"status": "in_progress"})
    assert r.status_code == 200 and len(r.json()) == 1

    # поиск по title (q)
    r = await client.get("/tasks", params={"q": "Alp"})
    assert r.status_code == 200 and len(r.json()) == 1 and r.json()[0]["title"] == "Alpha"

    # пагинация
    r1 = await client.get("/tasks", params={"limit": 2, "offset": 0})
    r2 = await client.get("/tasks", params={"limit": 2, "offset": 2})
    assert len(r1.json()) == 2 and len(r2.json()) >= 1  # 2+1 при трёх задачах

@pytest.mark.asyncio
async def test_404_on_get_update_delete(client):
    unknown = "00000000-0000-0000-0000-000000000000"
    assert (await client.get(f"/tasks/{unknown}")).status_code == 404
    assert (await client.patch(f"/tasks/{unknown}", json={"title": "x"})).status_code == 404
    assert (await client.delete(f"/tasks/{unknown}")).status_code == 404

@pytest.mark.asyncio
async def test_422_validation_errors(client):
    # пустой title при создании
    assert (await client.post("/tasks", json={"title": ""})).status_code == 422
    # пустой title при обновлении
    r = await client.post("/tasks", json={"title": "ok"})
    tid = r.json()["id"]
    assert (await client.patch(f"/tasks/{tid}", json={"title": ""})).status_code == 422
