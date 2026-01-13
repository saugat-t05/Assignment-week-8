# You are managing an e-commerce inventory database. Given a list of product
# dictionaries, write a Python program using a filter() and lambda function to
# extract and display only the products that are currently in stock (instock: True)
# products = [
#  {'id': 1, 'name': 'laptop', 'category': 'electronics', 'price': 1200, 'instock': True},
#  {'id': 2, 'name': 'smartphone', 'category': 'electronics', 'price': 800, 'instock':
# False}
# ] 

products=[ {'id': 1, 'name': 'laptop', 'category': 'electronics', 'price': 1200, 'instock': True},
 {'id': 2, 'name': 'smartphone', 'category': 'electronics', 'price': 800, 'instock':
 False}] 

instock_products= list(filter(lambda p: p['instock'],products))
print(instock_products)