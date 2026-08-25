'''

Create a program that asks the user to enter their name and their age. Print out a message addressed to them that tells them the year that they will turn 100 years old. Note: for this exercise, the expectation is that you explicitly write out the year (and therefore be out of date the next year)
'''
from datetime import date

today = date.today()
today_year = today.year

user = input("Enter Person's name: ")
age = int(input("Enter your age: "))
y = today_year - age + 100
print(f"Current_Year: {today_year}")
print(f"The year that Person's age will turn 100 years old: {y}")