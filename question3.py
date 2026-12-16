import random
while True:
  roll=input("Do you want to roll the dice?(yes/no):")
  if roll=="yes":
    print("Dice:",random.randint(1,6))
  else:
    print("Thank you!")
    break
