# Accept first set
set1 = set(map(int, input("Enter numbers for Set 1 (separated by spaces): ").split()))
# Accept second set
set2 = set(map(int, input("Enter numbers for Set 2 (separated by spaces): ").split()))

# Find common elements
common_elements = set1 & set2  # or set1.intersection(set2)

print(f"Set 1: {set1}")
print(f"Set 2: {set2}")
print(f"Common elements: {common_elements}")
