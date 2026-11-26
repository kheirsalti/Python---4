# 1. Zahlen ausgeben / Print numbers
for number in range(1, 21):
    print(number)
print("Fertig!")

# 2. Zahlen multiplizieren / Multiply numbers
counter1 = 1
for number in range(1,21):
    counter1 = number * counter1
print(counter1)    

# 3. Durch 4 teilbare Zahlen zählen und addieren
# Count and add numbers divisible by 4
counter = 0
sum = 0
for number in range(1,21):
    if number % 4 ==0:
     counter =  counter + 1
     sum = number + sum
print(counter)
print (sum)



