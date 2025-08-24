# Original list of words
words = ["python", "java", "react", "django", "AI", "chatbot"]

# List comprehension for odd length words
odd_length_words = [word for word in words if len(word) % 2 != 0]

print(f"Original list: {words}")
print(f"Words with odd number of characters: {odd_length_words}")
