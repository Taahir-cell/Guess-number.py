import random
lower_bound = 1
upper_bound =10
max_attempts = 12
secret_number = random .randint(lower_bound, upper_bound)

def get_guess():
    while True:
            guess = int(input("Guess a number between 1 and 10"))
    if lower_bound <= guess <= upper_bound
return guess

else:
     Print("Invalid input. PLease enter a number within the specified range.") 
def check_guess (guess, secret_number)
     if guess == secret_number:
          return "Correct"
     elif guessn < secret number:
return "Too low"
    else:
return "Too high"
def play_game():
     attempts = 0
     won = False

     while attempts < max_attempts
     attempts += 1
     guess = get_guesses()
     result = check_guess(guess, secret_number)
     if result == "Correct":
          print(f" Congratulations! You guessed the secret number {Secret_number}" in {attempts} attempts.)
          won = True
          break
     else:
          print(f"{result}. Try again!")
if not won:
     Print(f"Sorry, you ran out of attempts! The secret number is {secret_number}.")
     if__name__=="__nain__"
     print(Welcome to the Number Guessing Game! )
     play_game()