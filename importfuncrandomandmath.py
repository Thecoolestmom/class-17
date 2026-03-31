import random
playing=True
number=str(random.randint(0,9))
print("i will think of a number from 0 to 9. you have to guess it one digit at a time")
print("the game ends when you get it correct")
while playing:
    guess=input("give me your best try\n")
    if number==guess:
        print("you win as much as i dont like ya winning")
        print("the number is ",number)
        break
    else:
        print("even tho this is rng you still are an idiot")

#activity 2
import random
while True:
    userAction=input("enter the choice of rock paper scissors")
    possibleAction=["rock","paper","scissors"]
    computerAction=random.choice(possibleAction)
    print("you choose ",userAction," computer played ",computerAction)
    if userAction==computerAction:
        print("its the same so its a tie")
    elif userAction=="rock":
        if computerAction=="scissors":
            print("the rock is the goat so you win")
        else:
            print("paper covers the rock and you lose >:D")
    elif userAction=="paper":
        if computerAction=="rock":
            print("the rock is covered so you win")
        else:
            print("scissors shredds the paper and you lose >:D")  
    elif userAction=="scissors":
        if computerAction=="paper":
            print("scissors shredds the paper and you win >:(")
        else:
            print("rock smashes the scissors and you lose >:D") 
    playagain=input("play again? Y/N")
    if playagain !="Y":
        break

#activity 3
import math
print("the floor and ceiling of 23.56 are",str(math.floor(23.56)),"and",str(math.ceil(23.56)))
x=10
y=-15
print("the value of x after copying the sign from y is ",str(math.copysign(x,y)))
print("the absolute value of -56 and 96 are ",str(math.fabs(-56)),"and",str(math.fabs(96)))
print("the gcd of 24 and 56 is ",str(math.gcd(24,56)))