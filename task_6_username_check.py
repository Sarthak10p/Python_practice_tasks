registered_users = ["Ram", "Sita", "Hari", "Gita"]
username=input("Enter your name").capitalize()
if username in registered_users:
    print("Name already exist")
if username not in (registered_users):
    print("Name is available")