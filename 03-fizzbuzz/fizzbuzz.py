# FizzBuzz
# TODO: Zahlen durchlaufen und pro Zahl ein Ergebnis ausgeben.
# Go through the numbers and print one result for each number.
for numm in range(1,101):
 if numm % 3 == 0 and  numm %5 == 0:
  print("FizzBuss")
 elif numm % 3 ==0:
  print("Fizz") 
 elif numm % 5 == 0:
  print("Buzz")
 else:
  print(numm) 

