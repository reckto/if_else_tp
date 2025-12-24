username = input("enter your username:")
password = input("enter your password:")
if username == ("admin") and password == ("password123"):
    print("login successful")
elif username != "admin":
    print("erroer: invalid username")
else:
    print("error: invalid password")
