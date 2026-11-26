total_price = 0

while True:
    print("\nMini-Kiosk")
    print("1 - Wasser: 1.50 Euro")
    print("2 - Kaffee: 2.80 Euro")
    print("3 - Gesamtpreis anzeigen")
    print("4 - Beenden")

    choice = input("Deine Auswahl: ").strip()

    if choice == "1":
        total_price += 1.50
        print("Wasser wurde hinzugefügt.")
    elif choice == "2":
        total_price += 2.80
        print("Kaffee wurde hinzugefügt.")
    elif choice == "3":
        print(f"Aktueller Gesamtpreis: {total_price:.2f} Euro")
    elif choice == "4":
        break
    else:
        print("Diese Auswahl gibt es nicht.")
        continue

print(f"Endgültiger Gesamtpreis: {total_price:.2f} Euro")
print("Danke für deine Bestellung!")
