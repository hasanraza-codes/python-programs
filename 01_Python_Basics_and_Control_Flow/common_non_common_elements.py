# Question:
# Write a program to find out and display the common
# and non-common elements in the list using membership operators.\

list1=[10,20,30,40]
list2=[20,30,50,60]

print("common elemant...")
for i in list1:
        if i in list2:
            print(i)

print("non commen elemant...")
for i in list1:
  if i not in list2:
      print(i)
for j in list2:
     if j not in list1:
          print(j)