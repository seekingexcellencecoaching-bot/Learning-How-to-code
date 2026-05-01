# Lesson 1: Python Basics
# In Python, lines that start with # are "comments" - Python ignores them
# They're just notes for the human reading the code

# --- PRINTING ---
# print() displays text on the screen
print("Hello, World!")
print("I am learning Python for cybersecurity!")

# --- VARIABLES ---
# Variables are like labeled boxes that store information
my_name = "Hacker in Training"
my_age = 25
is_learning = True

print(my_name)
print(my_age)
print(is_learning)

# --- GETTING INPUT FROM THE USER ---
# input() asks the user to type something
username = input("Enter a username to check: ")
print("You entered:", username)

# --- SIMPLE LOGIC ---
# We can make decisions with if/else
if len(username) < 6:
    print("WARNING: That username is short, passwords should be longer!")
else:
    print("OK: Username length looks reasonable.")
