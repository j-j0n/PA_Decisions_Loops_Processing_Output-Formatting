# Jon Alvarez
# 05/23/2026
# Guessing game and loop demo
name = input("What is your name? ")
student_id = input("What is your studentID? ")

secret_num = 5
attempts = 0

print("Please guess a number between 1 and 10...")

while True:
    guess = int(input())
    attempts += 1

    if guess < secret_num:
        print("You guessed too low")
        print("Please guess a number between 1 and 10...")
    elif guess > secret_num:
        print("You guessed too high")
        print("Please guess a number between 1 and 10...")
    else:
        print(f"Congratulations, {name}! You guessed the number in {attempts} tries!")
        break

print("\nOutput from the 'while' loop:")
count = 1
while count <= 5:
    result = secret_num + count
    print(f"{secret_num} incremented by {count} is {result}")
    count += 1

print("\nOutput from the 'for' loop:")
for i in range(1, 6):
    result = secret_num + i
    print(f"{secret_num} incremented by {i} is {result}")
