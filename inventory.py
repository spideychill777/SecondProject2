# --- INVENTORY MANAGEMENT SYSTEM ---
from addproducts import add_product    # Importing the function to add products to the inventory
from showinventory import show_inventory # Importing the function to display the current inventory
from calculatestats import calculate_stats # Importing the function to calculate inventory statistics

inventory = [] # Initializing an empty list to store product dictionaries

def main_menu(): # Main menu loop to interact with the user
    while True: # Displaying the main menu options
        print("""
    ╔════════════════════════════════════╗
    ║   INVENTORY MANAGEMENT SYSTEM      ║
    ╠════════════════════════════════════╣
    ║  (1) ➕ ADD PRODUCT                ║
    ║  (2) 📦 SHOW INVENTORY             ║
    ║  (3) 📊 CALCULATE STATS            ║
    ║  (4) 🚪 QUIT MENU                  ║
    ╚════════════════════════════════════╝
    """)

        choice_menu = input("Please select an option (1-4): ")

        if choice_menu == "1":
            add_product(inventory) # Correct call to add_product function
        elif choice_menu == "2":
            show_inventory(inventory) # Correct call to show_inventory function
        elif choice_menu == "3":
            calculate_stats(inventory) # Correct call to calculate_stats function
        elif choice_menu == "4":
            print("\n👋 Thank you, goodbye!")
            break  
        else:
            print("\n❌ Invalid option. Please try again.")

if __name__ == "__main__": # Ensuring the main menu runs when the script is executed
    main_menu()