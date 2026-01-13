# Write a Python program that implements a simple user registration and login
# system with the following requirements:
# Create a global dictionary called users_db to store user information. Implement a
# register_user(username, password, email) function that:
#  Checks if the username already exists and returns ‘Username
# already exists’ if it does
#  Stores the user's password and email in the database
#  Returns a success message in the format: Registration successful for
# {username}
# Implement a login_user(username, password) function that:
#  Returns ‘User not found’ if the username doesn't exist
#  Returns ‘Incorrect password’ if the password is wrong
#  Returns ‘Welcome back, {username}’ if login is successful
#  Test the program by registering three users:
#  ram with password ‘ram123’ and email ‘ram@email.com’
#  shyam with password ‘shyam456’ and email ‘shyam@email.com’
#  hari with password ‘hari231’ and email ‘hari@emai  

users_db={}
def register_user(username, password, email): 
    if username in users_db: 
        return 'username a;ready exists'
    users_db[username]={'password':password,'email':email}
    return f"registration succesfull for {username}"  

def login_user(username,password): 
    if username not in users_db: 
        return 'user not found'
    if users_db[username]['password']!= password: 
        return 'incorrect password' 
    return f'welcome back {username}!!' 

print(register_user('ram', 'ram123', 'ram@email.com'))
print(register_user('shyam', 'shyam456', 'shyam@email.com'))
print(register_user('hari', 'hari231', 'hari@email.com'))

print(login_user('ram', 'ram123'))