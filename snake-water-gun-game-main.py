
#Refined Version some of mine raw


import random

'''
1 for snake 
-1 for water
0 for gun
'''
computer = random.choice([1,0,-1])
youstr = input("Enter Your Choice (s/w/g): ")
youDict = {"s" : 1 , "w" : -1 , "g" : 0}
you  = youDict[youstr]

choiceDict = {
    1: "Snake",
    -1: "Water",
    0: "Gun"
                 }

print(f"You Choose :{choiceDict[you]}")
print(f"Computer Choose : {choiceDict[computer]}")
if(computer == you):
    print("It's a Draw")

else:
    if computer == -1 and you == 1:
        print("You Win")

    elif computer == -1 and you == 0:
        print("You Lose")

    elif computer == 1 and you == -1:
        print("You Lose")

    elif computer == 1 and you == 0:
        print("You Win")

    elif computer == 0 and you == -1:
        print("You Win")

    elif computer == 0 and you == 1:
        print("You Lose")
    else:
        print("Something Went Wrong")