# You are developing a data-cleaning tool for a messaging application. The
# application collects user input which may contain special characters like @, #, !,
# %, etc., which could be problematic during processing or searching. To sanitize
# this input, your task is to replace all special characters with a # symbol, while
# keeping letters and digits unchanged. Write a Python program that:
#  Accepts a string input from the user.
#  Replaces all non-alphanumeric characters (special characters) with #.
#  Prints the cleaned string. 

text = input("Enter text: ")

cleaned = ''.join(ch if ch.isalnum() else '#' for ch in text)
print(cleaned)
