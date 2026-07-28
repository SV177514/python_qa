import pytest
import requests

@pytest.fixture(scope="session")
def base_url():
    return "https://jsonplaceholder.typicode.com"

@pytest.fixture
def user_response(base_url):
    return requests.get(f"{base_url}/users/{1}")

