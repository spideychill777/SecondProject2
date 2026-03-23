def calculate_stats(inventory): # Task 4: Function to calculate and display inventory statistics

    print("\n" + "="*40)
    print("📊 INVENTORY STATISTICS")
    print("="*40)

    if not inventory: # Check if the inventory list is empty
        print("⚠️ No data available to calculate statistics.")
    else:
        total_value = 0
        total_items = 0

        # Loop to process each dictionary
        for product in inventory:
            # Accumulate the total value of the stock
            total_value += (product['price'] * product['quantity'])
            # Sum the total number of units
            total_items += product['quantity']

        print(f"🔹 Total products registered: {len(inventory)}")
        print(f"🔹 Total units in stock:      {total_items}")
        print(f"🔹 Total inventory value:    ${total_value:,.2f}")
    
    print("="*40)