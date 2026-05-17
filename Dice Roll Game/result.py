from computer_choice import computer_choice
def outcome(choice):

    comp=computer_choice()
    print("Computer's choice is : ",comp)
    
    if choice==computer_choice():
        return "Won"
    else:
        return "Lost"