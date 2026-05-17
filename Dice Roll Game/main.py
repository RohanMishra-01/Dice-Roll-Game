from utils import possibilities
from result import outcome
def dice_roll():
    while True:
        print("-"*20,"WELCOME TO THE GAME","-"*20)
        choice=int(input("Enter a number between 1-6: "))

        if type(choice)!=int:
            print("Kindly enter a number!")
            break
        
        if choice not in possibilities:
            print("Enter a valid number!! ")
            break

        output=outcome(choice)
        if output=="Won":
            print("You Won!!")
            break
        else:
            print("You lost, kindly try again !")

dice_roll()
