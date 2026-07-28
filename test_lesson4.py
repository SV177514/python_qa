
def test_login_success():
    # Arrange (підготовка даних)
    response = {"status_code": 200, "body": {"token": "abc123"}}

    # Act (дістаємо що перевіряємо)
    actual_code = response["status_code"]

    # Assert (перевірка)
    assert actual_code == 200

def test_login_fail():
    # Arrange (підготовка даних)
    response =  {"status_code": 401, "body": {"error": "Invalid password"}}

    # Act (дістаємо що перевіряємо)
    actual_code = response["status_code"]

    # Assert (перевірка)
    assert actual_code == 401

def test_admin_role ():
    # Arrange (підготовка даних)
    response =  {"status_code": 200, "body": {"is_admin": True}}

    # Act (дістаємо що перевіряємо)
    actual_code = response["body"]["is_admin"]

    # Assert (перевірка)
    assert actual_code == True
