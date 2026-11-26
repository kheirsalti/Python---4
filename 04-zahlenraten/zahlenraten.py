import random

numm = random.randint(1 , 20)

print("Hallo User Enter a nummer between 1 - 20")
numm2=0
counter = 0

while numm2 != numm:
  counter = counter + 1
  user_nummer =int(input("Can you guess the nummber"))
  if user_nummer > numm:
     print("Zu gross")
  elif user_nummer < numm:
    print("Zu klein")
  else: 
    print("Richtig geraten!")
    break
print(counter)  