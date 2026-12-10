while True:
choice = int(input("What do you want to do 1,addition 2,subtraction 3,multiplcation 4,division 5,nothing"))
if choice == 5:
break
elif choice not in (1,2,3,4):
print("Choixe doesn't match")
continue
x = float(input("Enter the first number: "))
y = float(input("Enter the second number: "))
if choice == 1:
print(f"Result: {x+y}")
elif choice == 2:
print(f"Result: {x - y}")
elif choice == 3:
print(f"Result: {x*y}")
else:
if y == 0:
print("Can't be divided by 0")
else:
print(f"Result: {x/y}")