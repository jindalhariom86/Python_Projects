import random

choices = ["Rock", "Paper", "Scissor"]
print("Rock, Paper, Scissor")
print("GAME STARTED!!")

print(f"Your choices are {choices}")

#           <----user input---->

user_choice = input("Enter your choice : ").capitalize()

#           <----Computer choice---->

computer_choice = random.choice(choices).capitalize()

#           <----Game Cases---->

if user_choice not in choices:
    print("Enter  valid choices!!")

elif(user_choice == computer_choice):
    print(f"Computer choice is {computer_choice}")
    print("Game Draw!!")

elif(user_choice == "Rock" and computer_choice == "Paper"):
    print(f"Computer choice is {computer_choice}")
    print("Computer win!!")

elif(user_choice == "Rock" and computer_choice == "Scissor"):
    print(f"Computer choice is {computer_choice}")
    print("You win!!")

elif(user_choice == "Paper" and computer_choice == "Rock"):
    print(f"Computer choice is {computer_choice}")
    print("You win!!")

elif(user_choice == "Paper" and computer_choice == "Scissor"):
    print(f"Computer choice is {computer_choice}")
    print("Computer win!!")

elif(user_choice == "Scissor" and computer_choice == "Paper"):
    print(f"Computer choice is {computer_choice}")
    print("You win!!")

elif(user_choice == "Scissor" and computer_choice == "Rock"):
    print(f"Computer choice is {computer_choice}")
    print("Computer win!!")


