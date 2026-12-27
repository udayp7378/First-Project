# Interactive Personal Data Collector
# Author: Uday Jitendra Patil

print("==========================================")
print(" Welcome to the Persnal Data Collector! ")
print("==========================================")
print()

# Collecting user details using input()
name = input("Enter your full name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height in meters: "))
favourite_number = int(input("Enter your favrite number: "))

print()
print("--- Collected Informtion ---")
print(f"Name : {name} | Type: {type(name)} | ID: {id(name)}")
print(f"Age : {age} | Type: {type(age)} | ID: {id(age)}")
print(f"Height (m) : {height} | Type: {type(height)} | ID: {id(height)}")
print(f"Favourite Number : {favourite_number} | Type: {type(favourite_number)} | ID: {id(favourite_number)}")

print()
print(f"Thank you, {name}, for using the Personal Data Collector. Goodbye!")