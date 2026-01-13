# Applying a 20% discount to all items in a shopping cart:
# price = [100, 50, 200, 75] implement using lambda function 

price = [100, 50, 200, 75] 

discounted= list(map(lambda p:p*0.8,price))
print(discounted)