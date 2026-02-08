import random
playing = True
while playing:
    outcome = input("roll the dice(y/n)").lower()
    roll1 = (random.randint(1, 6))
    roll2 = (random.randint(1, 6))
    if outcome == "y":
        print(f"{roll1},{roll2}")
    elif outcome == "n":
        print("thanks for playing")
    else:
        print("invalid choice")
        break
