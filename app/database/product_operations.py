from app.database.connection import get_connection

def create_product(name ,description ,price , stock, category_id):

    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        query = """
        INSERT INTO products
        (name ,description ,price , stock, category_id)
        VALUES (%s,%s,%s,%s,%s)
        """
        values = (name ,description ,price , stock, category_id)

        cursor.execute(query,values)
        connection.commit()

        print("product created successfully")
        return True

    
    except Exception as error:
        connection.rollback()
        print(f"Error : {error}")
        return False
    
    
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()


def get_all_products():
    connection = get_connection()

    if connection is None:
        return []
    
    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = "SELECT * FROM products"

        cursor.execute(query)

        return cursor.fetchall()
    except Exception as error:
        print(f"Error : {error}")
        return []

    finally:
        if cursor: 
            cursor.close()      
        connection.close()



def update_product(id, new_price ,new_stock):

    connection = get_connection()
    if connection is None:
        return []
    cursor = None

    try:
        cursor = connection.cursor()

        query = """UPDATE products
                    SET price = %s , stock =  %s
                    WHERE id = %s"""
        value = (new_price,new_stock,id)

        cursor.execute(query,value)

        connection.commit()
        return cursor.rowcount > 0
    except Exception as error:
        connection.rollback()
        print(f"Error : {error}")
        return []

    finally:
        if cursor:
            cursor.close()
        connection.close()


def delete_product(id):
    connection = get_connection()
    if connection is None:
        return False
    cursor = None

    try:
        cursor = connection.cursor()
        query = "DELETE FROM products WHERE id = %s"
        value = (id,)

        cursor.execute(query,value)
        connection.commit()
        return cursor.rowcount > 0
    except Exception as error:
        connection.rollback()
        print(f"Error {error}")
        return[]

    finally:
        if cursor:
            cursor.close()
        connection.close()