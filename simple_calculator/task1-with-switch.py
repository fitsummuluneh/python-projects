while True:
    choice = input("What do you want to do? 1,addition 2,subtraction 3,multiplcation 4,division and q,to quit: ")
    if choice in {"1", "2", "3", "4", "q"}:
        if choice == "q":
            print("Thanks for visiting!")
            break
        else:
            x = float(input("First number: "))
            y = float(input("Second number: "))
            match choice:
                case "1": print(f"result: {x+y}")
                case "2": print(f"result: {x-y}")
                case "3": print(f"result: {x*y}")
                case "4": print(f"result: {x/y}") 
    else:
        print("Wrong choice!")
