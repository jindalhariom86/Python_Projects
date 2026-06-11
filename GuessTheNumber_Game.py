from random import randint

computer_guess = randint(1, 100)
player_guess = -1
number_of_guess = 0

while(player_guess != computer_guess):
    number_of_guess += 1
    player_guess = int(input("Guess the number : "))
    if(player_guess > computer_guess):
        print("Enter lower number!!")
    else:
        print("Enter higher number!!")

print(f"You Guessed correct number {computer_guess} in {number_of_guess}!!")
