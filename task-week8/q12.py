# Develop a Python program for managing product inventory using a dictionary
# stored in a list.
# 1. Initialize inventory as a list of dictionaries: [{'name': 'Laptop', 'price': 50000,
# 'quantity': 5}]
# 2. Menu options:
#  Add new product (name, price, quantity)
#  View all products in a formatted table
#  Update product details (by product name)
#  Delete a product
#  Calculate total inventory value
#  Exit
#  3. Ensure price and quantity are positive numbers
#  4. Prevent duplicate product names
#  5. Show confirmation messages for all operations  

inventory=[{'name': 'Laptop', 'price': 50000,'quantity': 5}] 

while True: 
    print('\n1 .Add product\n2 .View products\n3 .Update products\n4 .delete products\n5 '
    '.calculate total value\n6 .Exit')  

    choice = int(input('enter your choice: '))
    if choice == 6: 
        break 

    if choice ==1:
        name=input('enter product name: ')
        price=int(input('enter price: '))
        quantity=int(input('enter quantity: '))  
        inventory.append({'name':name, 'price':price, 'quantity':quantity})  
        print('product added succesfully')
    
    elif choice==2: 
        for item in inventory: 
            print(item['name'], item['price'], item['quantity'])  
    
    elif choice==3: 
        index_number= int(input('enter a index number: '))
        i=0
        if i>=0 and i<len(inventory): 
            print('\n1 .name\n2 price\n3 quantity')  

            choice=int(input('enter your choice'))
            if choice==1: 
             name=input('enter a name: ')
             inventory[0]['name']=name 
             print('updated succesfully')  
            elif choice==2:  
             price=int(input('enter new price: ')) 
             inventory[0]['price']=price 
            elif choice==3: 
             quantity=int(input('enter a new price: '))
             inventory[0]['quantity']=quantity 

    elif choice == 4:
        name = input("Enter product name to delete: ")
        found = False

        for item in inventory:
            if item['name'].lower() == name.lower():
                inventory.remove(item)
                found = True
                print("Product deleted successfully")
                

        if not found:
            print("Product not found")

    elif choice == 5:
        total = 0
        for item in inventory:
            total += item['price'] * item['quantity']
        print("Total Inventory Value:", total)

    




    

