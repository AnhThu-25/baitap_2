# 1. Guess The Number Game
import random

money = 100
wins = 0
losses = 0
print("Welcome to Guess The Number Game!")
print("Level: easy (10 attempts), medium (6 attempts), hard (5 attempts)")
print("Each game cost $5. You start with $100.\n")
while money >= 5:
    level = input("Choose your level (easy, medium or hard):").lower()
    if level == "easy":
        attempts = 10
    elif level == "medium":
        attempts = 6
    elif level == "hard":
        attempts = 3
    else:
        print("Invalid level, default = medium")
        attempts = 6
    computer_number = random.randint(1,100)
    money -=5
    print(f"\n--- New Game | Level: {level} | Attempts: {attempts} ---")
    i = 1
    while i <= attempts:
        your_number = int(input(f"Attempt{i}/{attempts} → Enter you choice [1,100]:"))
        if your_number == computer_number:
            print("Correct!")
            wins += 1
            break
        elif your_number > computer_number:
            print("Too high!")
        else:
            print("Too low!")
        i += 1
    else:
        print(f"Out of attempts! The number was {computer_number}.")
        losses += 1
    print(f"Money left: ${money}")
    if money < 5:
        print("Not enough money to play again.")
        break
    cont = input("Do you want to continue? [y/n]:").lower()
    if cont != "y":
        break
print("\n--- Game Over ---")
print(f"Wins: {wins}")
print(f"Losses: {losses}")
print(f"Money: ${money}")

# 2.
print("--- TAI/XIU (2 dice) ---\nRule: Sum > 5 → Tai, otherwise → Xiu.")
while True:
    try:
        money = int(input("Enter your starting money (>0):"))
        if money > 0: break
    except: pass
    print("Invalid amount.")
wins = losses = tai_cnt = xiu_cnt = rounds = 0
while money > 0:
    while True:
        try:
            bet = int(input(f"\nBalance {money}. Place your bet (1..{money}):"))
            if 1 <= bet <= money: break
        except: pass
        print("Invalid bet.")
    while True:
        g = input("Your guess (Tai/Xiu) [T/X]:").strip().lower()
        g = "tai" if g.startswith("t") else ("xiu" if g.startswith("x") else "")
        if g: break
        print("Please enter Tai or Xiu (T/X).")
    d1, d2 = random.randint(1,6), random.randint(1,6)
    s= d1 + d2
    out = "tai" if s > 5 else "xiu"
    rounds += 1
    tai_cnt += (out == "tai")
    xiu_cnt += (out == "xiu")
    print(f"{d1} + {d2} = {s} → {"TAI" if out == "tai" else "XIU"}")
    if g == out:
        wins += 1
        money += bet
        print(f"You won! +{bet}. Balance: {money}")
    else:
        losses += 1
        money -= bet
        print(f"You lost! -{bet}. Balance: {money}")
    if money <= 0:
        print("You ran out of money.")
        break
    if input("Play again? [y/n]:").strip().lower() != "y":
        break
print("\n--- STATS ---")
print(f"Rounds: {rounds} | Tai: {tai_cnt} | Xiu: {xiu_cnt}")
print(f"Wins: {wins} | Losses: {losses}")
print(f"Final balance: {money}")