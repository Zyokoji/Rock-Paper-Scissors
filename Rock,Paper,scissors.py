from random import randint

t = ["r", "p", "s"]

computer = t[randint(0,2)]      #randomizes

player = False

name = input("Enter your name: ")    #for the scoring system
You = 0
PC = 0
print("Type 'reset' to reset score")

message = " "

def win():  #defines win
    global You
    You += 1
    print(message)
    print('Computer =', PC, '\n', name, '=', You)

def lose():    #defines lose
    global PC
    PC += 1
    print(message)
    print('Computer =', PC, '\n', name, '=', You)

while player == False:            #lets the player choose
    player = input("Rock, Paper, Scissors?(r, p, s)")  #just add another line of the same to make it 2 players name it player 2 and remove pc for player 2.

    if player == computer:       #if its a tie
        print("Tie!")
        print('Computer =', PC)
        print(name, '=', You)

    elif player == "r":                           #conditions to win/lose
        if computer == "p":
            message = "You lose!", "Paper covers Rock"
            lose()
        else:
            message = "You win!", "Rock crushes Scissors"
            win()

    elif player == "s":
        if computer == "r":
            message = "You lose!", "Rock crushes Scissors"
            lose()
        else:
            message = "You win!", "Scissors cuts Paper"
            win()

    elif player == "reset":          #resets score
        You = 0
        PC = 0
        print("The score has been reset!")

    else:
        print("That's not a valid play. Please select a valid option!")

    player = False    #keeps loop going. to make it only run 3 times change to for_in range(3) if want more just change the number.
    computer = t[randint(0,2)]   #makes computer choose different outcome