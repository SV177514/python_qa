import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_create_post():
    new_post={"title":"Заголовок", "body": "опис", "userId":1}
    response=requests.post(f"{BASE_URL}/posts", json=new_post)

    assert response.status_code==201
    assert response.json()["title"] == "Заголовок"

def test_update_post():
    updated_post={"title":"Новий Заголовок", "body": "новий опис", "userId":1}
    response=requests.put(f"{BASE_URL}/posts/1",json=updated_post)

    assert response.status_code==200
    assert response.json()["title"] == "Новий Заголовок"
    assert response.json()["body"] == "новий опис"

def test_patch_post():
    updated_post={"title":"Новий Змінений Заголовок"}
    response=requests.patch(f"{BASE_URL}/posts/1",json=updated_post)

    assert response.status_code==200
    assert response.json()["title"] == "Новий Змінений Заголовок"

def test_delete_post():
    response=requests.delete(f"{BASE_URL}/posts/1")
    assert response.status_code==200



def test_post_structure():
    response = requests.get(f"{BASE_URL}/posts/1")
    post = response.json()

    # Перевіряємо що всі обов'язкові поля є у відповіді:
    assert "id" in post,      "Немає поля id!"
    assert "title" in post,   "Немає поля title!"
    assert "body" in post,    "Немає поля body!"
    assert "userId" in post,  "Немає поля userId!"

    # Перевіряємо типи даних:
    assert isinstance(post["id"], int),      "id має бути числом!"
    assert isinstance(post["title"], str),   "title має бути рядком!"
    assert isinstance(post["userId"], int),  "userId має бути числом!"


@pytest.mark.parametrize("post_id",[1,2,3])
def test_filter_by_user(post_id):
    response = requests.get(f"{BASE_URL}/comments",
    params={"postId":post_id})
    posts = response.json()

    assert response.status_code == 200

    # Перевіряємо що всі пости належать юзеру 1:
    for post in posts:
        assert post["postId"] == post_id

