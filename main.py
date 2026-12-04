from orders import get_all_orders, create_order, get_order_by_id, update_order, delete_order
from decimal import Decimal


def get_order_details():
    customer_id = int(input("Enter Customer ID: "))
    product_name = input("Enter Product Name: ")
    quantity = int(input("Enter Quantity: "))
    unit_price = Decimal(input("Enter Unit Price: "))

    return customer_id, product_name, quantity, unit_price 


# interface
def main_menu():
    print(
        '''Main Menu
        Press 1 to see all Orders.
        Press 2 to search Order.
        Press 3 to insert an Order.
        Press 4 to update an Order.
        Press 5 to delete an Order.
        Press 6 to exit.
        '''
    )
    
def main():
    while True:
        main_menu()

        choice = input("Enter you choice : ")
        if choice == '6':
            break

        elif  choice =='1':
            rows = get_all_orders()
            if rows:
                for row in rows:
                    print(row)
            else:
                print('No Records Found')

        elif choice == '2':
            input_id = int(input('enter the OrderID : '))
            order = get_order_by_id(input_id)

            if order is not None:
                print('Order is found.')
                print(order)
            else:
                print('Order is not found.')

        elif choice =='3':
            customer_id, product_name, quantity, unit_price = get_order_details()
            order_id = create_order(customer_id, product_name, quantity, unit_price)
            print(f'Order_id {order_id} created successfully!')

        elif choice =='4':
            input_order_id = int(input("Enter OrderID : "))
            input_new_quantity = int(input("Enter new Quantity : "))
            input_new_status = input('Enter new Status : ').capitalize()
            updated_order_id = update_order(input_order_id, input_new_quantity, input_new_status)

            if updated_order_id is not None:
                print('Order Updated successfully!')
            else:
                print('coudnt update.')

        elif choice == '5':
            user_input = int(input('Enter OrderID for deletion : '))
            result = delete_order(user_input)

            if result is not None:
                print(f'OrderID {result} successfully deleted.')
            else:
                print('coudnt able to delete')

        else:
            print('Please enter right input.')


if __name__ == "__main__":
    main()