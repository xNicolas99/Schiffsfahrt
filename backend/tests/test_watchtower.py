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

Base.metadata.create_all(bind=engine)

def test_get_settings():
    response = client.get("/api/v1/settings/")
    assert response.status_code == 200
    data = response.json()
    assert data["watchtower_interval"] == 24
