import pytest
from src.clients.api_client import APIClient
from src.config.settings import settings

@pytest.fixture(params=["test1","test2"])
def client(request):
    u=request.param
    return APIClient(u, settings.USERS[u])
