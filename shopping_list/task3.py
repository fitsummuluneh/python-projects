shop_list = []
print("Welcome to your shopping page😊")
while True:
  print("\nMenu")
  print("1. Add item")
  print("2. Remove item")
  print("3. Show list")
  print("4. Quit")
  choice = input("Choose what you want to do: ").strip()
  if choice in {"1","2","3","4"}:
    if choice == "1":
      item = input("What would you like to add: ").strip().lower()
      if item == "":
        print("Nothing added?")
      elif item in shop_list:
        print("Item already exists!")
      else:
        shop_list.append(item)
        print(f"Added {item} to the list.")
    elif choice == "2":
      if len(shop_list) == 0:
        print("Shopping list is empty!")
      else:
        removed_item = input("What would you like to remove? ").strip().lower()
        if removed_item in shop_list:
          shop_list.remove(removed_item)
          print(f"{removed_item} removed!")
        else:
          print("No item matched!")
    elif choice == "3":
      if len(shop_list) == 0:
        print("No item added yet!")
      else:
        for x in range(len(shop_list)):
          print(f"{x+1} {shop_list[x]}")
    else:
      print("Have a good time😊")
      break
  else:
    print("Choose only from the alternatives!")
    

        
        
