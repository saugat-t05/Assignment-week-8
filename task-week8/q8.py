# Create a function, skip_two that takes a list as input, and returns a list that: Starts
# with the second element of the input. While skipping every two elements. Does
# not keep any element whose index is greater than 11 

def skip_two(lst):
    return [lst[i] for i in range(1, min(len(lst), 12), 3)]

print(skip_two(list(range(20))))
