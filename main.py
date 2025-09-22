
'''
water = -1
snake = 1
gun = 0

'''
import random

computer = random.choice([-1, 0, 1])

youstr = input("Enter your choice: ")
youDict = {"s": 1, "w" : -1, "g" : 0}
you = youDict[youstr]
reverseDict = {1 : "Snake", -1 : "Water" , 0 : "Gun"}
print(f"You chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")

if(you == computer):
    print("Draw")
else:
    if(you == 1 and computer == -1):    
        print(f"You won!")
        
    elif(you == 0 and computer == -1):
        print(f"You lost!")

    elif(you == -1 and computer == 0):
        print(f"You won!")

    elif(you == 1 and computer == 0):
        print(f"You lost!")

    elif(you == 0 and computer == 1):
        print(f"You won!")
        
    elif(you == -1 and computer == 1):
        print(f"You lost!")

    else:
        print("Something went wrong")