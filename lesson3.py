users = [
    {"email": "anna@test.com",  "is_active": True},
    {"email": "ivan@test.com",  "is_active": False},
    {"email": "olga@test.com",  "is_active": True},
    {"email": "petro@test.com", "is_active": False},
]
    
def chek_users(a,expected_code):
        actual_code = a["is_active"]
        email = a["email"]

        if actual_code == expected_code:
            print("✅ Активний:", email)
        else:
            print("❌ Неактивний:", email)

for a in users:
    chek_users(a,True)


responses = [
    {"url": "/home",    "status_code": 200},
    {"url": "/about",   "status_code": 200},
    {"url": "/admin",   "status_code": 403},
    {"url": "/profile", "status_code": 500},
    {"url": "/api",     "status_code": 200},
]

def check_all_responses(response, expected_code):
     actual_code = response["status_code"]
     url = response["url"]

     if actual_code == expected_code:
          print(url, "✅ PASS")
     elif actual_code == 500:
        print("❌Критична помилка, зупиняємо всі тести")
        return "stop"
     else:
        print(url,"❌ FAIL")
    
for response in responses:
    result = check_all_responses(response,200) 
    if result == "stop":
        break

   
