def add(x,y):
  huh = x+y
  return huh;
def sub(x,y):
  huh = x-y
  return huh
def mult(x,y):
  huh = x-y
  return huh
def div(x,y):
  huh = x/y
  return huh
while True:
  choice = input("What do you want to do? + , - , * , /\n")
  if choice in {"+","-","*","/"}:
    i = float(input("First number:"))
    f = float(input("Second number:"))
    if choice == "+":
      print(add(i,f))
    elif choice == "-":
      print(sub(i,f))
    elif choice == "*":
      print(mult(i,f))
    else:
      print(div(i,f))
  else:
    print("Choose only from the given choices!")
  
