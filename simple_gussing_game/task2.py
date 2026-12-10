import random
secret_number = random.randint(1,15)
total_guss = 0
print("Guss the secrete number it's b/n 1 and 15")
while True:
  guss = int(input("Take a Guss: "))
  total_guss += 1
  if guss < secret_number:
    print("Guss too low")
  elif guss > secret_number:
    print("Guss too high")
  else:
    print(f"You've got it in {total_guss} try!")
    break