print("=" * 45)
print("WELCOME TO THE PILOT GAME OF CHOICE")
print("=" * 45)

# starting to interact with the player

name = input("What is your name? ")
try:
    age = int(input("How old are you? "))
except ValueError:
    print("Invalid information. Please enter a number for your age.")
    exit()

print (f"Hello Dear {name}, you are {age} years old.")

health = 100

#-------Checking age-------

if age < 18:
    print("You must be 18+ to play this game.")
    exit()




print("[OK] You are old enough to play.")
print("Choose wisely. Your decisions matter.")

wants_to_play = input("Do you want to play? [yes/no]").lower()
if wants_to_play != "yes":
     print("See you soon, come back when you are ready to play.")
     exit()

#-------Game start-------

print ("---GAME START---")
print (f"You start the game with {health} of health points.")

print("CAUTION! A bear is chasing you!!!")
left_or_right = input("Try to escape! There are two options, run for left or right? (left/right) ").lower()

#-------Left choice-------

if left_or_right == "left":
    print("You reach a lake.")
    ans = input("Do you go AROUND or ACROSS it?(across/around)").lower()

    if ans == "around":
        health -=5
        print("Congratulations! You safely go around the lake.")
        print(f"Running was exhausting. You lost 5 health points.\nCurrent health: {health}")
                
    elif ans == "across":
        health -=50
        print("Crocodiles attack you!")
        print(f"You barely survive. Lost 50 health points.\nCurrent health: {health}")
    else:
        print("You hesitate what to do and lose time.\n"
              "Now you have to use 10 health points to use energy and run!")
        health -= 10
    print(f"Current health: {health}")

    if health <= 0:
        print("GAME OVER!")
        exit()        

    ans = input("You see an abandoned house and a jungle on your way.\n"
                "Where do you go?(house/jungle)").lower()
    if ans == "house":

        health -= 30
        print("Ops! You got attacked by a wolf that was inside of the house!\n"
              f"You lost 30 health points. Current health: {health}")
                
    elif ans == "jungle":
        health -= 15
        print("Good job! You got rid of the bear BUT You did not see the snake passing\n"
                "and stepped on the snake and got bitten")
        print(f"Luckily, the snake is not venomous,\nYou lost 15 health points.Current health {health}")     
        print("You are now lost in the Jungle!")
        print("After hours of walking, you find a road.")
        print("A rescue team spots you and helps you escape!")
        print("YOU WIN!")
        exit()

    else:
        print("You are too nervous that could not choose the path.")
        print("The bear suddenly attack you causing a real damage!")
        print(f"You lose 80 health points. Current health: {health}")
        health -= 80                   
        

#-------Right Path-------

elif left_or_right == "right":
    print("High cliff ahead!")
    print(" OH NO! The bear is right behind you!")

    fight_or_jump = input("Fight the bear or jump??[fight/jump]").lower()
    
    if fight_or_jump == "fight":
        health -=80
        print("Such an good instinct to fight for your life!\n"
                "You are luck the bear did not kill you and left.")
        print(f"However, you almost die and lost 80 health points.\nCurrent health: {health}")
                
    elif fight_or_jump == "jump":
        health =0
        print("Ops! You really jumped off the Cliff...")
        print("There is no way you can survive!")
        print("GAME OVER!")
        exit()
    else:
        print("You freeze and the bear attack you.")
        health = 0

# Neither Right or Left

else:
    print("You freeze and the bear Attacked.")
    health = 0


if health <= 0:
    print("GAME OVER! You lost all your health points.")
    print("Try to make better choices next time!")
else:
    print(f"You survived with {health} points.\nCONGRATULATIONS!!!")












