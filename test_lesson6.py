
def test_user_status(user_response):
     assert user_response.status_code == 200

def test_user_name(user_response):
    
    assert user_response.json()["name"] == "Leanne Graham"


def  test_user_email(user_response):
    email=user_response.json()
    assert email["email"] == ""