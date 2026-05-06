import random

print("Hearts and Spades Game")
digits = random.sample(range(10), 4)
secret = ''.join(map(str, digits))
#secret = str(1035)
guesses = 0
hearts = 0
spades = 0
while True:
    guess = input("Enter a guess (4 unique digits): ")
    guesses += 1
    hearts = sum(1 for i in range(4) if guess[i] == secret[i])
    spades = sum(1 for i in range(4) if guess[i] in secret and guess[i] != secret[i])
    if guess == secret:
        print("You won in ", guesses, " guesses!")
        break
    print(hearts, " hearts, ", spades, " spades")

