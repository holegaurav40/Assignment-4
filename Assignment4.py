#1 Number checker
'''number = int(input("Enter a number: "))
if number > 0:
    print("The number is positive")

elif number < 0:
    print("The Number is Negative")

else:
    print("The Number is Zero") 

#2 Driving eligibility
age = int(input("Enter your age: "))
if age >= 18:
    print("Your are eligibile for driving licence")

else:
    print("You are not eligibile")  '''

'''#3 Grading System
marks = int(input("Enter your marks: "))
if marks >= 90:
    print("Grade A")

elif marks >=75 and marks < 90:
   print("Grade B")

elif marks >=60 and marks < 75:
    print("Grade C")

else:
    print("Fail") '''      

#4 Nested Login check
is_login_in =True
is_admin =False
if is_login_in and is_admin:
    print("Welcom Admin")#if both True

elif is_login_in and not is_admin:
    print("Wellcome User")#if user is logged in but not admin

else:
    print("Please login")  

'''#5 Max of 3 numbers
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

if num1 >= num2 and num1 >+ num3:
    print(num1,"Largest number is num1")

elif num2 >= num1 and num2 >= num3:
    print(num2,"largest number is num2")

else:
    print(num3,"largest number is num3")    '''

'''#6 Even and odd checking
num = int(input("Enter your number: "))
if num % 2 ==0:
    print(num,"is even number")
else:
    print(num,"is odd number")'''

'''#7 pasaword validation
correct_password = "Admin123"
password = input("Enter your password: ")

if password == correct_password:
    print("Access granted")

else:
    print("Access Denied")'''

'''#8  Leap year checker
year = int(input("Enter a year: "))
if (year % 4 == 0) and (year % 100 != 0 or year % 400 == 0):
    print(year,"is a leap year")
else:
    print(year,"is not leap year")'''

#10 Rock,Paper,Scissors game
import random

choice = ["rock", "paper", "scissors"]
user_choise = input("Enter your choise(rock,paper,scissors): ").lower()
computer_choise = random.choice(choice)

print("computer choise: ", computer_choise)
print("user_choice: ", user_choise)

if user_choise == computer_choise:
    print("It's a Tie")

elif (user_choise == "rock" and computer_choise == "scissors")\
    or(user_choise == "paper" and computer_choise == "rock")\
    or(user_choise == "scissors" and computer_choise == "paper"):
    print("You win")

else:
    print("You lose")
