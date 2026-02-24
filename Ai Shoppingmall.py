# Mega Mall Simulation with Billing
total_bill = 0
shopping_mall = True

print("--- Welcome to the Python Mega Mall ---")

while shopping_mall:
    print(f"\n[ Current Bill: ${total_bill} ]")
    print("Main Menu:")
    print("1. Mobile Store")
    print("2. Grocery Store")
    print("3. Clothing Store")
    print("4. Back (Checkout & Exit)")
    
    choice = input("\nWhere would you like to go? (1-4): ")

    if choice == "1":
        # --- MOBILE STORE (Nested While Loop) ---
        print("\n--- Mobile Store ---")
        shopping_mobile = True
        while shopping_mobile:
            brand = input("Choose: Apple, Samsung, or Back to Menu: ").lower()
            if brand == "apple":
                model = input("Select: iPhone 15 ($799) or 15 Pro ($999)? ").lower()
                if model == "15 pro":
                    total_bill += 999
                    print("iPhone 15 Pro added.")
                elif model == "15":
                    total_bill += 799
                    print("iPhone 15 added.")
                else: print("Model not found.")
            
            elif brand == "samsung":
                model = input("Select: S24 ($1199) or Z Fold ($1799)? ").lower()
                if model == "s24":
                    total_bill += 1199
                    print("S24 added.")
                elif model == "z fold":
                    total_bill += 1799
                    print("Z Fold added.")
                else: print("Model not found.")
            
            elif brand == "back":
                shopping_mobile = False  # Breaks inner loop
            else:
                print("Brand not available.")

    elif choice == "2":
        # --- GROCERY STORE (Nested For Loop) ---
        print("\n--- Grocery Store ---")
        try:
            items_count = int(input("How many items do you want to scan? "))
            for i in range(items_count):
                item = input(f"Item {i+1} (Fruit $5, Bread $3, Milk $4): ").lower()
                if item == "fruit":
                    total_bill += 5
                elif item == "bread":
                    total_bill += 3
                elif item == "milk":
                    total_bill += 4
                else:
                    print("Item not recognized. $0 added.")
            print(f"Processed {items_count} items.")
        except ValueError:
            print("Invalid input. Returning to main menu.")

    elif choice == "3":
        # --- CLOTHING STORE (If-Elif-Else) ---
        print("\n--- Clothing Store ---")
        section = input("Choose: Mens, Womens, or Kids: ").lower()
        if section == "mens":
            total_bill += 50
            print("Menswear item added ($50).")
        elif section == "womens":
            total_bill += 65
            print("Womenswear item added ($65).")
        elif section == "kids":
            total_bill += 30
            print("Kidswear item added ($30).")
        else:
            print("Invalid section.")

    elif choice == "4":
        # --- EXIT / BACK ---
        print("\n" + "="*30)
        print(f"FINAL RECEIPT: ${total_bill}")
        print("="*30)
        print("Thank you for shopping! Goodbye.")
        shopping_mall = False  # Breaks the main loop

    else:
        print("Invalid choice. Please enter 1, 2, 3, or 4.")