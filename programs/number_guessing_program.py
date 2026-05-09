import random

print("Guess The Number between 1 - 10");

guessNumber = random.randint(1, 10);


attempts = 1;

while True:
    userGuessedNumber = input("Enter Number ").strip();

    if userGuessedNumber == "" or not userGuessedNumber.isdigit():
        print("Please Enter a Number");
        continue;

    userGuessedNumber = int(userGuessedNumber);

    if (userGuessedNumber < 1 or userGuessedNumber > 10):
        print("Number should be in 1 and 10");
        continue;
    
    attempts += 1;

    if(guessNumber < userGuessedNumber):
        print("Your guess is too high. " + str(userGuessedNumber));
        continue;
    elif(guessNumber > userGuessedNumber):
        print("Your guess is too low. " + str(userGuessedNumber));
        continue;
    elif(userGuessedNumber == guessNumber):
        print(str(userGuessedNumber) + " Correct. You Guessed Number in " + str(attempts) + " attempts" )
        break      
    