text = input("Dein Text / Your text: ").lower()
counter =0
counter1 =0
counter2 =0
for letter in text:
    if letter == "a":
        counter = counter +1
    elif letter == "e":
        counter1 = counter1 +1
    elif letter == "i":
         counter2 = counter2 +1  
       
print(counter)
print (counter1)
print (counter2)




