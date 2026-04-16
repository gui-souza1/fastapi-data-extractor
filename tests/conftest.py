import pytest
from fastapi.testclient import TestClient

from fastapi_data_extractor.app import app


@pytest.fixture
def cliente():
    return TestClient(app)
