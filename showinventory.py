def show_inventory(inventory): # Function to display the current inventory in a user-friendly format

    new_func(inventory)

def new_func(inventory):
    print("\n" + "═"*45)
    print("📋 CURRENT STOCK")
    print("═"*45)

    if not inventory: # Check if the inventory list is empty
        print("⚠️ The inventory is currently empty.")
    else:
        # Loop through each product dictionary
        for product in inventory:
            print(f"🔹 Product: {product['name']:<15} | "
                  f"Price: ${product['price']:>8.2f} | "
                  f"Qty: {product['quantity']:>5}")
    
    print("═"*45)