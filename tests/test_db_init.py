import os, importlib, pytest

@pytest.mark.asyncio
async def test_init_db_creates_sqlite_file(monkeypatch, tmp_path):
    db_path = tmp_path / "t.db"
    monkeypatch.setenv("DB_URL", f"sqlite+aiosqlite:///{db_path}")
    import app.db as db
    importlib.reload(db)
    await db.init_db()
    assert db_path.exists()
