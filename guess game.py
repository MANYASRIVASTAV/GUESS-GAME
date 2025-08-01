from random import randint

#Creating global constant
EASY_LEVEL_TURNS=10
HARD_LEVEL_TURNS=5



#Function to check user' guess AGAINST actual answer
def check_answer(user_guess, actual_answer,turns):
    if user_guess>actual_answer:
        print("too high.")
        return turns - 1
    elif user_guess<actual_answer:
        print("too low.")
        return turns - 1
    else:
        print("you got it")

#Function to set difficulty
def set_difficulty():
   level= input("choose a difficulty.Type 'easy' or 'hard'.")
   if level=="easy":
       return EASY_LEVEL_TURNS
   else:
       return HARD_LEVEL_TURNS

def game():
    # Choosing a random number between 1 and 100
    print("welcome to the guessin game!")
    print("I am thinking of a number betweeen 1 and 100")

    answer = randint(1,100)
    print(f'the correct answer is {answer}')

    turns=set_difficulty()
   

    guess = 0
    while guess!=answer:
        print(f"YOU HAVE {turns} ATTEMPTS REMAINING")
        #Let the user guess a number
        guess = int(input("make a guess:"))
        turns = check_answer(guess,answer,turns)
        if turns==0:
            print("you lost")
            return
#TRACK THE NO. OF TURNS AND REDUCE BY 1 IF THEY GET IT WRONG

game()

