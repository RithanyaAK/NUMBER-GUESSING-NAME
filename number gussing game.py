import random

print("Welcome To Number Guessing Game!!!")
print("Guess The Number Between 1 TO 100")
# "randomint" ku badhila "randint" nu maathiyachu
secret_number = random.randint(1, 100) 

for i in range(1, 8):
    try:
        user_input = int(input("Enter The Number:"))
        
        # Ellam ore nerkotil (alignment) irukka vaithullom
        if user_input < 1 or user_input > 100:
            print("Invalid Number ! Please Enter The Number Between 1-100")
        elif user_input > secret_number:
            print("Your Number Higher! ")
        elif user_input < secret_number:
            print("Your Number lesser! ")
        else:
            print("Your Guessed Number Is Correct!")
            break
            
    except ValueError:
        print("Invalid Characters, Not Recognized. Please Enter The Number Between 1-100 to Play This Game !")

# Indha block for loop mudinja piragu run aagum
if secret_number == user_input:
    print(f"Congratulations, You Have Guessed The Number {secret_number} In {i} Attempts")
else:
    print("Sorry! All Your Trials is Exceeded. Try Again!!")      