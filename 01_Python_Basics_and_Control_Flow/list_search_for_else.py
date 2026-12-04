# Question:
# Write a program to search an element in the list using for loop
# and also demonstrate the use of else with for loop.

lst=[10,30,50,20,40]
search=int(input("Search an Element :"))
for i in lst:
    if i==search:
        print("Number is found")
        break
else:
    print("Number is not found")