import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock

import os
os.environ["CONFIG_DIR"] = "./test_config"

from main import app
from app.core.database import get_db, Base, engine
from app.models.user import User

client = TestClient(app)

def override_get_current_active_user():
    return User(username="admin", is_2fa_enabled=False, requires_password_change=False)

from app.core.deps import get_current_active_user
app.dependency_overrides[get_current_active_user] = override_get_current_active_user

@pytest.fixture
def mock_docker():
    with patch('app.api.routers.docker_routes.ensure_docker') as mock_ensure:
        mock_client = MagicMock()
        mock_ensure.return_value = mock_client
        mock_container = MagicMock()
        mock_container.short_id = "123"
        mock_container.name = "test-container"
        mock_container.status = "running"
        mock_container.image.tags = ["nginx:latest"]
        mock_container.attrs = {'Created': '2023-01-01T00:00:00Z', 'NetworkSettings': {'Ports': {}}}
        mock_client.containers.list.return_value = [mock_container]
        yield mock_client

def test_list_containers(mock_docker):
    response = client.get("/api/v1/docker/containers")
    assert response.status_code == 200
    assert response.json()[0]["name"] == "test-container"
