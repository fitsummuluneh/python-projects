expenses = []

print("----- EXPENSE TRACKER MENU -----")
while True:
  print("1. Add Expense")
  print("2. View All Expenses")
  print("3. View Total Spent")
  print("4. View Total Per Category")
  print("5. Delete Expense")
  print("6. Exit")
  choice = int(input("Enter your choice (1-6):"))
  
  if choice in {1,2,3,4,5,6}:
    if choice == 1:
      descr = input("Enter expense description: ").strip()
      if not descr:
        print("Error: Description cannot be empty!")
        continue

      amt_input = input("Enter expense amount: ")
      amt = float(amt_input)
      if amt <= 0:
        print("Error: Amount must be greater than zero!")
        continue

      cat = input("Enter expense category: ").strip()
      expenses.append({"desc": descr, "amt": amt, "cat": cat})
      print("Expence added!")
      
    elif choice == 2:
      if len(expenses) == 0:
        print("No Expence added yet!")
      else:
        for e in expenses:
          print(f"Category: {e['cat']} | Amount: {e['amt']:.2f} | Description: {e['desc']}")
          
    elif choice == 3:
      total = 0
      if len(expenses) == 0:
        print("No Expence added yet!")
      else:
        for e in expenses:
          total += e['amt']
        print(f"Total: {total:.2f}")
        
    elif choice == 4:
      if len(expenses) == 0:
        print("No Expence added yet!")
      else:
        totals = {}
        for e in expenses:
          totals[e["cat"]] = totals.get(e["cat"], 0) + e["amt"]
        for cat, total_amt in totals.items():
          print(f"Category: {cat} | Amount: {total_amt:.2f}")
          
    elif choice == 5:
      if len(expenses) == 0:
        print("No Expence added yet!")
      else:
        delet = input("Description of Expence to delete: ").strip()
        match_index = -1
        for i in range(len(expenses)):
          if expenses[i]['desc'] == delet:
            match_index = i
            break
        if match_index != -1:
          del expenses[match_index]
          print(f"Expence {delet} successfully deleted!")
        else:
          print("No name Matched!")
          
    else:
      print("Goodbye!")
      break
  else:
    print("Wrong choice!")
