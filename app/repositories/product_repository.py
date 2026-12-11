from app.database.connection import get_connection


class ProductRepository:
    def __init__(self):
        pass
    def create(self ,product):
        connection = get_connection()
        if connection is None:
            return False
        cursor = None

        try:
            cursor = connection.cursor()
            query = """
                    INSERT INTO products
                    (category_id, name, description, price, stock)
                    VALUES (%s,%s,%s,%s,%s)"""
            value = (
                product.category_id,
                product.name,
                product.description,
                product.price, 
                product.stock 
            )

            cursor.execute(query,value)
            connection.commit()

            return True
        except Exception as error:
            connection.rollback()
            print(f"Error : {error}")
            return []
        finally:
            if cursor:
                cursor.close()
            connection.close()

    def get_all(self):
        connection = get_connection()
        if connection is None:
            return False
        cursor = None
        try:
            cursor = connection.cursor(dictionary=True)
            query = "SELECT * FROM products"
            cursor.execute(query)
            products = cursor.fetchall()
            connection.commit()

            return products
        except Exception as error:
            print(f"Error : {error}")
            connection.rollback()
            return []
        finally:
            if cursor:
                cursor.close()
            connection.close()


    def get_by_id(self , product_id):
        connection = get_connection()
        if connection is None:
            return []
        cursor = None
        try:
            cursor = connection.cursor(dictionary=True)
            query = "SELECT * FROM products WHERE id = %s"
            value = (product_id,)
            cursor. execute(query,value)
            products = cursor.fetchone()
            
            return products
        except Exception as error:
            print(f"Error: {error}")
            
            return []
        finally:
            if cursor:
                cursor.close()
            connection.close()

    def update(self ,product_id, new_price , new_stock):
        connection = get_connection()
        if connection is None:
            return False
        cursor = None
        try:
            cursor = connection.cursor()
            query = """UPDATE products 
                    SET price = %s , stock = %s
                    WHERE  id = %s"""
            values = (new_price,new_stock,product_id)
            cursor.execute(query,values)
            connection.commit()
            return cursor.rowcount > 0 
        except Exception as error:
            print(f"Error : {error}")
            connection.rollback()
            return False
        finally:
            if cursor:
                cursor.close()
            connection.close()


    def delete(self , product_id):
        connection = get_connection()
        if connection is None:
            return False
        cursor = None
        try:
            cursor = connection.cursor()
            query = "DELETE FROM products WHERE id = %s"
            value = (product_id,)
            cursor.execute(query,value)
            connection.commit()
            return cursor.rowcount > 0
        except Exception as error:
            print(f"Error : {error}")
            connection.rollback()
            return False
        finally:
            if cursor:
                cursor.close()
            connection.close()