from database import get_connection
from contextlib import closing
import pyodbc

#fetching orders
def get_all_orders():

    with closing(get_connection()) as connection:
        with closing(connection.cursor()) as cursor:

            cursor.execute('select * from dbo.PracticeOrders')
            rows = cursor.fetchall()

    return rows



#inserting orders
def create_order(customer_id, product_name, quantity, unit_price):
                
    query = '''insert into dbo.PracticeOrders (CustomerID, ProductName, Quantity, UnitPrice)
                output INSERTED.OrderID
                values(?, ?, ?, ?)
                '''
    values = (customer_id, product_name, quantity, unit_price)            
    
    with closing(get_connection()) as connection:
        with closing(connection.cursor()) as cursor:   
            try:
                cursor.execute(query, values)
                order_id = cursor.fetchone()[0]
                connection.commit()
                return order_id

            except pyodbc.Error as error:
                print('Failed to order', error)
                connection.rollback()
                raise



#searching by order_id
def get_order_by_id(order_id):
    with closing(get_connection()) as connection:
            with closing(connection.cursor()) as cursor:

                try:
                    query = 'select * from dbo.PracticeOrders where OrderID = ?'
                    cursor.execute(query, (order_id,))
                    result = cursor.fetchone()
                    return result
                except pyodbc.Error as error:
                    print('Record not found.', error)
                    raise



#updatation 
def update_order(order_id, new_quantity, new_status):
    with closing(get_connection()) as connection:
        with closing(connection.cursor()) as cursor:

            query = '''update dbo.PracticeOrders
                        set Quantity= ?,
                            Status = ?
                        output INSERTED.OrderID
                        where OrderID = ?'''
            values = (new_quantity, new_status, order_id)
            try:
                cursor.execute(query, values)
                result = cursor.fetchone()
                connection.commit()
                return result[0] if result is not None else None
            except pyodbc.Error as error:
                print('updation failed.')
                connection.rollback()
                raise



#Deletion
def delete_order(order_id):
    with closing(get_connection()) as connection:
            with closing(connection.cursor()) as cursor:

                query = '''
                            delete from dbo.PracticeOrders
                            output deleted.OrderID
                            where OrderID = ?
                        '''
                try:
                    cursor.execute(query, (order_id,))
                    result = cursor.fetchone()
                    connection.commit()
                    return result[0] if result is not None else None
                except pyodbc.Error as error:
                    print('failed to delete.', error)
                    connection.rollback()
                    raise