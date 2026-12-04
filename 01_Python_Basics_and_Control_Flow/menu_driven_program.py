# Question:
# Write a menu-driven program to perform the following:
# 1. Find Area of Circle
# 2. Find Area of Triangle
# 3. Find Area of Square
# 4. Find Simple Interest
# 5. Exit
# Use match-case.

print("....Menu....")
print("1.Find Area of circle")
print("2.Find Area of triangle")
print("3.Find Area of square")
print("4.Find Simple interest")
print("5.exit")
ch=input("Enter your choice :")

match ch:
    case '1':
        r =eval(input("Enter a radius :"))
        area=3.14 * r * r
        print("Area of circle=",area)
    case '2':
        b=eval(input("Enter a base :"))
        h=eval(input("Enter a hight"))
        area=(b*h)/2
        print("Area of triangle =",area)
    case '3':
        s=eval(input("Enter a side :"))
        area=s*s
        print("Area of square = ",area)
    case '4':
        p=eval(input("Enter Principal Ammount:"))
        t=eval(input("Enter Time :"))
        rate=eval(input("Enter Rate :"))
        Si=(p*t*rate)/100
        print("Simple Interest = ",Si)
    case '5':
        print("programme exited....")
    case _:
        print("Invalid choice")
  
