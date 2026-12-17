import random

'''
1 for snake 
-1 for  water  
0 for gun
'''

computer = random.choice([-1, 0, 1])
youstr = input("Enter your choice (s for snake, w for water, g for gun): ").strip().lower()
youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}

if youstr not in youDict:
    print("Invalid choice! Please enter s, w, or g.")
    raise SystemExit(1)

you = youDict[youstr]

# by now we have two number jisme you aur computr h

print(f"You chose: {reverseDict[you]}\nComputer chose: {reverseDict[computer]}")

if computer == you:
    print("It's a Draw!")

elif (computer == -1 and you == 1) or (computer == 1 and you == 0) or (computer == 0 and you == -1):
    print("You Win!")

else:
    print("You Lose!")
