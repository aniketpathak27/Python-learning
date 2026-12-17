''' The game() function in a program lets a user play a game and returns the score as an integer. You need to read a file ‘Hi-score.txt’ which is either blank or contains the previous Hi-score. You need to write a program to update the Hi-score whenever the game() function breaks the Hi-score.
'''
import random
from pathlib import Path

def game():
    print("Your are playing the game..")
    score = random.randint(1, 62)
    # Fetch the high score
    with open(Path(__file__).parent / "newscore.txt") as f:
        hiscore = f.read()
        if(hiscore!=""):
            hiscore = int(hiscore)
        else:
            hiscore = 0

    print(f"Your Score: {score}")
    if(score>hiscore):
        # write this hi-score in the file
        with open(Path(__file__).parent / "newscore.txt", "w") as f:
            f.write(str(score))

    return score

game()
