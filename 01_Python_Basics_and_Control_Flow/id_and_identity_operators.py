# Question:
# Create a program to display memory locations of two variables
# using id() function, and then use identity operators
# to compare whether two objects are same or not.

x=eval(input("Enter 1st obj :"))
y=eval(input("Enter 2nd obj :"))
print("id of x : ",id(x))
print("id if y :",id(y))

print("chack tow objects are same or not...")
if x is y:
    print("Yes,both are same")
else:
    print("both are not same")