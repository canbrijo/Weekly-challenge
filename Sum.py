# Accept user input
numbers = input("Enter numbers separated by spaces: ")

# Convert input string into a list of integers
num_list = list(map(int, numbers.split()))

# Compute the sum
total_sum = sum(num_list)

# Output
print(f"The list of numbers is: {num_list}")
print(f"The sum of all numbers is: {total_sum}")
