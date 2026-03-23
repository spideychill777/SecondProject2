def add_product(inventory): # Task 2: Function to add a new product to the inventory list

    print("\n--- ➕ Add New Product ---")
    try: # Task 1: Input validation for quantity and price
        name = input("Enter product name: ").strip().capitalize()
        # Validation: Ensure name is not empty
        if not name:
            print("❌ Error: Product name cannot be empty.")
            return

        quantity = int(input("Enter quantity (integer): "))
        price = float(input("Enter price (e.g., 500.50): "))

        # Creating the dictionary and adding it to the list
        new_product = {
            "name": name,
            "quantity": quantity,
            "price": price
        }
        inventory.append(new_product)
        print(f"✅ Success: '{name}' added to inventory.")

    except ValueError:
        # Task 1: Handling non-numeric input for quantity or price
        print("❌ Data Error: Quantity must be a whole number and Price must be decimal.")