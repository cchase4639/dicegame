import random

def roll_dice(num_dice):
    return [random.randint(1, 6) for _ in range(num_dice)]

while True:
    play = input("Would you like to roll dice? (y/n): ").lower()
    if play != "y":
        print("Thanks for playing!")
        break

    try:
        num_dice = int(input("How many dice would you like to roll? "))
        if num_dice < 1:
            print("Please enter a positive number.")
            continue
    except ValueError:
        print("Please enter a valid number.")
        continue

    results = roll_dice(num_dice)
    print(f"You rolled: {results} (Total: {sum(results)})")