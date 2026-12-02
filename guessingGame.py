import random 

secret_number = random.randint(1,100) # Function to randomly generate numbers
attempt = 0
attempt_max = 7

print("Welcome to the Number Guessing Game! I'm thinking of a number between 1 and 100.")
print("You have 7 attempts to guess this number.")

while attempt < attempt_max:
        try:
            guess = int(input("Whats your guess? ")) 

        except ValueError: #function which then tells it what to do next
               print("Thats not a number, try again.")
               continue 
        if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100")
                continue

        attempt += 1 #increase the counter attempts
        attempts_left = attempt_max - attempt 

        if guess < secret_number:
                print(f"Number too small! You have {attempts_left   }  attempts left.")
                if attempts_left == 0 : 
                    print("You lose, no attempts left!")
                    print(f"I was thinking about  {secret_number}")

              
        elif guess > secret_number:
                print(f"Number too large! You have {attempts_left}  attempts left.")
                if attempts_left == 0 : 
                    print("You lose, no attempts left!")
                    print(f"I was thinking about  {secret_number}")
                              
        
        else: 
                print("Congratulations! You guessed the number correctly!")
                break 