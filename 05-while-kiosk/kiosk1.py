counter =0
total_price = 0
wasser_price = 1.50
coffee_price = 2.80
while True:

    print(f"""
    1. Water: 1.50 euros
    2. Coffee: 2.80 euros
    3. Show total price
    4. Quit
    5. rest total price
    """)
    num = int(input("Enter Dein Nummer: "))
    if num == 4:
        break
    elif num == 1:
        total_price += wasser_price
        counter += 1
        print(total_price)
    elif num == 2:
        total_price += coffee_price
        counter += 1
        print(total_price)
    elif num == 3:
        print(total_price)
    elif num ==5:
        total_price=0
        counter =0
        print(total_price)

    else:
        print("Bitte nur von 1 bis 5 !!! ")
print("Total Price Ist : ", total_price)   
print("total items :" ,counter)    
    
 
 