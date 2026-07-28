import requests

def test_get_user_status():
    # Arrange — робимо реальний запит
    response = requests.get("https://jsonplaceholder.typicode.com/users/1")

    # Act — дістаємо дані
    status_code = response.status_code
    user_data = response.json()

    # Assert — перевіряємо
    assert status_code == 200
    assert user_data["id"] == 1
    assert user_data["name"] != ""

def test_create_post():
    # Arrange — дані які відправляємо
    new_post = {"title": "Test post", 
                "body": "Test body",
                "userId": 1}

    # Act — POST запит
    response = requests.post(
        "https://jsonplaceholder.typicode.com/posts",
        json=new_post  # ← відправляємо як JSON
    )

    # Assert
    assert response.status_code == 201  # 201 = Created
    assert response.json()["title"] == "Test post"
  
