# Write a python function that calculates the sum of all numbers in a given range.
# Requirements:
#  Create a function named calculate_sum that takes two parameters: start
# and end.
#  Use a for loop to iterate through all numbers from start to end
#  Return the total sum of all numbers in that range 

def calculate_sum(start, end):
    total = 0
    for i in range(start, end + 1):
        total += i
    return total

print(calculate_sum(1, 10))
