response = {
    "status_code": 201,
    "body": {
        "token": "xyz999",
        "user": "anna@test.com",
        "is_admin": True
    }
}

def check_response(response, expected_code):
    #                ↑                ↑
    #         весь словник       що МИ очікуємо
    
    actual_code = response["status_code"]  # ← беремо з response автоматично!
    
    if actual_code == expected_code:
        print("✅ PASS. Статус:", actual_code)
    else:
        print("❌ FAIL. Очікували:", expected_code, "Отримали:", actual_code)

# Ми вручну пишемо тільки ОЧІКУВАНЕ значення (200)
# Фактичне (201) береться з response само!
check_response(response, 200)

def get_user_info (response):
    return {
    "email":response["body"]["user"],
    "is_admin":response ["body"]["is_admin"]
    }

user_info = get_user_info(response)
print("Email:", user_info["email"])
print("Aдмін роль - ",user_info["is_admin"])