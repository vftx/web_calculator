import asyncio
import pytest
from httpx import AsyncClient

@pytest.fixture
async def test_client():
    from backend.src.main import app

    async with AsyncClient(app=app, base_url="http://testserver") as client:
        yield client
