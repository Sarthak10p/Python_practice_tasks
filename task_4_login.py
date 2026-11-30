stored_username = "Ram"
stored_password = "Python123"
username = input("Enter the username").capitalize()
password = input("Enter the password")
if username == stored_username and password == stored_password:
    print("Login successful both username and password are correct")
else:
    print("Icorrect username or password")
if username == stored_username:
    print("Your username is correct")
else:
    print("Incorrect username")
if password == stored_password:
    print("Your password is correct")
else:
    print("Incorrect password")