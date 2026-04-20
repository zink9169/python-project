def signup(username , password):
    message = username + "account is ready"
    return message
username = input("Enter Account Name")
password = input("Enter Account Password")

print(signup(username, password))

print(signup(username))

