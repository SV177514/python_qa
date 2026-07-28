print("Привет! Python работает!")
response = {
    "status_code": 200,
    
    "body": {
        "token": "abc123",
        "user": "ivan@mail.com",
        "is_admin": False
    }
}
status_code = response ["status_code"]

print (status_code)
print ("почта юзера:",response["body"] ["user"]) 
if status_code == 200:
    print("✅ Тест прошёл")
elif status_code == 404:
    print("Страница не найдена")
else:
    print("⚠️ Неожиданный статус:")

is_admin = response["body"]["is_admin"]
if is_admin == True:
      print("Пользователь — администратор")
elif is_admin == False:
     print("Обычный пользователь")
     