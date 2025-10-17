import random
n=random.randint(1,100)
a=-1
guess=0
while a!=n:
    guess += 1
    a=int(input("guess the number between 1 to 100:"))
    if a>n:
        print("Please make a lower guess")
    elif a<n:
        print("Please make a higher guess")
    elif a==n: 
        print("you guessed it right") 
print(f"you guessed the number in {guess} attempts")    