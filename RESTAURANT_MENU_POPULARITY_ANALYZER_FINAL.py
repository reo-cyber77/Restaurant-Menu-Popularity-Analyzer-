def input_customer_orders():
    orders = []
    # Loop for 4 customers as per the simulation requirements
    for i in range(1, 5):
        order_input = input(f"Enter Customer {i} order: ")
        # Convert string to list of words, then to a set
        orders.append(set(order_input.split()))
    print("Orders successfully saved!")
    return orders

def view_all_orders(orders):
    if not orders:
        print("No orders recorded yet.")
        return
    print("\n===== CUSTOMER ORDERS =====")
    for i, order in enumerate(orders, 1):
        print(f"Customer {i}: {order}")

def find_common_items(orders):
    if not orders: return
    
    # Create a set of every unique item across all orders[cite: 1]
    all_items = set()
    for o in orders:
        all_items.update(o)
    
    print("\n===== COMMON FOOD ITEMS ANALYSIS =====")
    most_popular = ""
    max_count = 0
    
    # Instead of a dictionary, we iterate through the unique items set
    for item in sorted(all_items):
        count = 0
        customer_refs = []
        for i, o in enumerate(orders, 1):
            if item in o:
                count += 1
                customer_refs.append(f"C{i}")
        
        print(f"{item} → {count} customers ({', '.join(customer_refs)})")
        
        # Track the item with the highest frequency[cite: 1]
        if count > max_count:
            max_count = count
            most_popular = item
            
    print(f"\nMOST POPULAR ITEM:\n➡ {most_popular} (appears in {max_count} orders)")

def unique_least_ordered(orders):
    if not orders: return
    all_items = set()
    for o in orders:
        all_items.update(o)

    print("\n===== LEAST ORDERED ITEMS =====")
    # Filter items that only appear in a low number of orders[cite: 1]
    for item in all_items:
        count = sum(1 for o in orders if item in o)
        if count <= 2:
            print(f"{item} → {count} customers")

def suggest_combos(orders):
    if len(orders) < 2: return
    
    print("\n===== COMBO MEAL SUGGESTIONS =====")
    # Use Set Intersection to find items commonly ordered together[cite: 1]
    combo1 = orders[0].intersection(orders[1])
    if combo1:
        print(f"🍔 Combo 1 (Best Seller): {' + '.join(combo1)}")
        print("→ High demand pairing based on shared order patterns.")
    
    # Use Set Union to suggest a full meal deal[cite: 1]
    full_meal = orders[0].union(orders[2])
    print(f"🍽 Combo 2 (Full Meal Set): {' + '.join(full_meal)}")

# --- Main Logic Shell ---
customer_orders = []

while True:
    print("\n===== RESTAURANT MENU ANALYZER =====")
    print("1. Input Customer Orders\n2. View All Orders\n3. Find Common Food Items")
    print("4. Find Unique / Least Ordered Items\n5. Suggest Combo Meals\n6. Exit")
    
    choice = input("Enter choice: ")

    if choice == '1':
        customer_orders = input_customer_orders()
    elif choice == '2':
        view_all_orders(customer_orders)
    elif choice == '3':
        find_common_items(customer_orders)
    elif choice == '4':
        unique_least_ordered(customer_orders)
    elif choice == '5':
        suggest_combos(customer_orders)
    elif choice == '6':
        print("Thank you for using Restaurant Menu Analyzer! System shutting down...")
        break
    else:
        print("Invalid choice. Please try again.")