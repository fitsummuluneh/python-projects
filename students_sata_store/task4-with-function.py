def view_all(students):
  if len(students) == 0:
    print("No student's added yet!")
  else:
    for name, info in students.items():
      print(f"Name: {name} | age: {info['age']} | score: {info['score']}")

def search_student(students):
  if len(students) == 0:
    print("No student's registered!")
  else:
    search_name = input("Enter name to search: ").strip()
    if search_name in students:
      info = students[search_name]
      print(f"🔍 Found! | age: {info['age']} | score: {info['score']}")
    else:
      print("No student matched the name!")

def update_grade(students):
  if len(students) == 0:
    print("The list is empty for now!")
  else:
    update_name = input("Enter name to update: ").strip()
    if update_name in students:
      scor = float(input("New score: "))
      students[update_name]["score"] = scor
      print("Score updated!")
    else:
      print("No name matched!")

def delete_student(students):
  if len(students) == 0:
    print("No student's registered!")
  else:
    deleted_name = input("Enter name to delete: ").strip()
    if deleted_name in students:
      del students[deleted_name]
      print(f"Successfully deleted {deleted_name}")
    else:
      print("No name matched!")

def add_student(students):
  name = input("Name: ").strip()
  if name == "":
    print("Name can't be empty!")
    return
  age = int(input("Age: "))
  score = float(input("Score: "))
  students[name] = {"age": age, "score": score}
  print(f"Student {name} added!")

def class_avg(x, y):
  avg = x / y
  return avg

print("Welcome to Student Record App😊")
students = {}
while True:
  print("1,Add Student")
  print("2,View All Students")
  print("3,Search Student")
  print("4,Update Grade")
  print("5,Delete Student")
  print("6,Calculate Class Average")
  print("7,Exit Program")
  choice = int(input("Choose what you want to do: "))
  if choice == 1:
    add_student(students)
  elif choice == 2:
    view_all(students)
  elif choice == 3:
    search_student(students)
  elif choice == 4:
    update_grade(students)
  elif choice == 5:
    delete_student(students)
  elif choice == 6:
    if len(students) == 0:
        print("Nothing added yet!")
    else:
      total_score = 0
      for name, info in students.items():
        total_score += info["score"]
      num_std = len(students)
      print(class_avg(total_score, num_std))
  elif choice == 7:
      break
  else:
      print("Choose the right choice!")
