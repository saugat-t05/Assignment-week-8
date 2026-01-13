# Create a simple calculator program using Python functions.
# Requirements:
# Create four separate functions: add(), subtract(), multiply(), and divide()
# Each function should take two numbers as parameters and return the result
# Create a main calculator() function that:
#  Displays a menu with options (Add, Subtract, Multiply, Divide, Exit)
#  Takes user input to select an operation
#  Gets two numbers from the user
#  Calls the appropriate function based on user choice
#  Displays the result 
#  Continues until the user chooses to exit 

def add(a,b):
    return a+b 
def sub(a,b): 
    return a-b
def mul(a,b):
    return a*b 
def div(a,b): 
    if b==0: 
        print('invalid')
    else: 
        return a/b 
def calculator():
    while True:
        print("\n1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Exit")
        choice = int(input("Choose an option: "))

        if choice == 5:
            break 
    
        a=int(input('enter first number: ')) 
        b=int(input('enter second number: ')) 

        if choice==1: 
            print(add(a,b))
        elif choice==2: 
            print(sub(a,b))
        elif choice==3:
            print(mul(a,b))
        elif choice==4: 
            print(div(a,b)) 
        else: 
            print('invalid choice')
calculator()
    