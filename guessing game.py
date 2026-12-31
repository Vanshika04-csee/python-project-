import random 
print("Welcome to the number guessing game")
print("I am thinking of a number between 1 to 100")
print("You have 5 chances to guess the correct number")
print("Please select difficulty level")
print("1.Easy")
print("2. Medium")
print("3.Hard")
secret_no = random.randint(1,100)
choice = int(input("Enter you choice:"))
if choice == 1:
    print("Great! You have selected the easy difficulty level.Let's start the game ")
    guess= int(input("enter ur guess no:"))
    while guess != secret_no:
            
            if guess < secret_no:
                print("Too low")
            else:
                print("To high")
            guess= int(input("enter ur guess no:"))
    if guess == secret_no:
        print("congrats u won")
        print("Game end")
                
            
    
elif choice ==2:
    print("Great! You have selected the medium difficulty level.Let's start the game ")
    guess= int(input("enter ur guess no:"))
    while guess != secret_no:
            
            if guess < secret_no:
                print("Too low")
            else:
                print("To high")
            guess= int(input("enter ur guess no:"))
    if guess == secret_no:
        print("congrats u won")
        print("Game end")
                
            
elif choice == 3:
    print("Great! You have selected the hard difficulty level.Let's start the game ")
    guess= int(input("enter ur guess no:"))
    while guess != secret_no:
            
            if guess < secret_no:
                print("Too low")
            else:
                print("To high")
            guess= int(input("enter ur guess no:"))
    if guess == secret_no:
        print("congrats u won")
        print("Game end")
else:
    print("Sorry! wrong input ,enter a valid choice")
        
