def input_customer_orders(order_of_the_customer, order_input, range_of_customer):
    order_of_the_customer.append(order_input)

def view_all_orders(order_of_the_customer, range_of_customer):
    if not order_of_the_customer:
        print('No orders have been placed yet.')
    else:
        length_of_orders = range(range_of_customer)
        set_of_orders = set(order_of_the_customer)
        union_of_orders = set.union(set_of_orders)

        for order_union, order_length in zip(union_of_orders, length_of_orders):
            print(f'Customer {order_length+1}: {order_union}')









customer_orders = []
print('===== RESTAURANT MENU ANALYZER =====')
print('1. Input Customer Orders',
      '\n2. View All Orders',
      '\n3. Find Common Food Items',
      '\n4. Find Unique / Least Ordered Items',
      '\n5. Suggest Combo Meals',
      '\n6. Exit')

while True:
    choice = input('Enter your choice: ')
    if choice == '1':
        customer = 0
        for customer in range(1, 5):
            order = input(f'Enter Customer {customer} order: ')
            input_customer_orders(customer_orders, order, customer)

    elif choice == '2':
        view_all_orders(customer_orders, customer)
    elif choice == '3':
        pass
    elif choice == '4':
        pass
    elif choice == '5':
        pass
    elif choice == '6':
        print('Exiting the system.....')
        break
    else:
        print('Invalid choice. Please try again.')