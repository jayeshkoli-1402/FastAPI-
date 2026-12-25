from collections.abc import AsyncGenerator, Generator

import pytest
from fastapi.testclient import TestClient
from httpx import AsyncClient

from storeapi.main import app
from storeapi.routers.post import Comments, Posts


@pytest.fixture()
def Client() -> Generator:
    yield TestClient


@pytest.fixture(autouse=True)
async def db() -> AsyncGenerator:
    Comments.clear()
    Posts.clear()
    yield


@pytest.fixture()
async def async_generator(Client) -> AsyncGenerator:
    async with AsyncClient(app=app, base_url=Client.base_url) as ac:
        yield ac
