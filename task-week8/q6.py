# You have a list of blacklisted domains. Write a Python program using a lambda
# function to filter a list of emails and return only the ones that are considered spam
# those that match any domain in the blacklist. 

emails=['ramshyam@hmail.com', 'shyamram@gmail.com', 'harikhadka@gmail.com', 'gopal@gmail.com'] 
blacklist=('ramhari@gmail.com','gmail@gmail.com')

spam_emails = list(filter(lambda e: e.endswith(blacklist), emails))
print(spam_emails)