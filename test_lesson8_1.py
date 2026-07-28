import requests

def test_login_success():
    # Basic Auth — найпростіший спосіб авторизації
    response = requests.get(
        "https://httpbingo.org/basic-auth/user/passwd",
        auth=("user", "passwd")  # ← логін і пароль
    )
    assert response.status_code == 200
    assert response.json()["authenticated"] == True

def test_login_fail():
    # Неправильний пароль
    response = requests.get(
        "https://httpbingo.org/basic-auth/user/passwd",
        auth=("user", "wrongpassword")
    )
    assert response.status_code == 401

def test_bearer_token():
    # Bearer token авторизація
    headers = {"Authorization": "Bearer mytoken123"}
    response = requests.get(
        "https://httpbingo.org/bearer",
        headers=headers
    )
    assert response.status_code == 200
    assert response.json()["authenticated"] == True