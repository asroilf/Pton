import pytest
from app import Pton

@pytest.fixture
def app():
    return Pton()

@pytest.fixture
def test_client(app):

    return app.test_app()
