import random 
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

questions = [
    {"number": 25, "question": "Is 25 a prime number?"},
    {"number": 13, "question": "Is 13 a prime number?"},
    {"number": 4, "question": "Is 4 a prime number?"},
    {"number": 19, "question": "Is 19 a prime number?"},
    {"number": 1, "question": "Is 1 a prime number?"}

]

score = 0

for question in questions:
    print(question["question"])
    answer = input("Your answer (yes/no): ")
    if (answer.lower()=="yes" and is_prime(question["number"])) or (answer.lower()=="no" and not is_prime(question["number"])):
        score += 1
        print("Correct!")
    else:
        if is_prime(question["number"]):
           print(f"sorry,{question['number']} is a prime number")
        else:
           print(f"sorry,{question['number']} is not a prime number")

print(f"Your final score is {score} out of {len(questions)}")

play_again = input("Do you want to play again? (yes/no): ")
if play_again.lower() == "yes":
    pass
    
