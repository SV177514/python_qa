import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

@pytest.mark.parametrize("post_id, expected_status", [
    (1, 200),
    (2, 200),
    (3, 200),
    (4, 200),
    (5, 200),
])
def test_post_exists(post_id, expected_status):
    response = requests.get(f"{BASE_URL}/posts/{post_id}")
    assert response.status_code == expected_status

@pytest.mark.parametrize("post_id, expected_user_id",[
    (1, 1),   # пост 1 належить юзеру 1
    (11, 2),  # пост 11 належить юзеру 2
    (21, 3),  # пост 21 належить юзеру 3  
])
def test_post_user_id(post_id, expected_user_id):
     response = requests.get(f"{BASE_URL}/posts/{post_id}")
     assert response.json()["userId"]== expected_user_id

@pytest.mark.parametrize("user_id",[1,2,3])
def test_user_email_not_empty(user_id, base_url):
     response = requests.get(f"{base_url}/users/{user_id}")
     assert response.json()["email"] != ""