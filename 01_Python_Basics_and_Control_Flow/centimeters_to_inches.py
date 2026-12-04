# Question:
# Write a Python program that asks the user to enter a length
# in centimeters. If the user enters a negative length,
# display an invalid entry message. Otherwise, convert
# the length to inches and print the result.
# (2.54 cm = 1 inch)

l=eval(input("Enter a length in cm :"))
if l < 0:
    print("Nagative langth")
else:
    inch=l/2.54
    print("result = ",inch,"inch")