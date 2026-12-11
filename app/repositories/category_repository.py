from app.database.connection import get_connection



class CategoryRepository:
    def __init__(self):
        pass
    def create(self , category):
        connection = get_connection()
        if connection is None:
            return False
        
        cursor = None

        try:
            cursor = connection.cursor()
            query = """INSERT INTO categories(name,description)
                       VALUES (%s ,%s)"""
            values = (category.name, category.description) 
            
            cursor.execute(query,values)
            connection.commit()
            return cursor.rowcount > 0
        except Exception as error :
            print(f"Error : {error}")
            connection.rollback()
            return False
        finally:
            if cursor:
                cursor.close()
            connection.close()

    def get_all(self):
        connection = get_connection()
        if connection is None:
            return []
        cursor = None
        try:
            cursor = connection.cursor(dictionary=True)
            query = "SELECT * FROM categories" 
            cursor.execute(query)
            return cursor.fetchall()

        except Exception as error:
            print(f"Error : {error}")
            return []
        finally:
            if cursor:
                cursor.close()
            connection.close()

    def get_by_id(self,category_id):
        connection = get_connection()
        if connection is None:
            return None
        cursor = None
        try:
            cursor = connection.cursor(dictionary=True)
            query = "SELECT * FROM categories WHERE id = %s"
            value = (category_id,)
            cursor.execute(query,value)
            return cursor.fetchone()
        except Exception as error:
            print(f"Error : {error}")
            return None
        finally:
            if cursor:
                cursor.close()
            connection.close()

    def update(self,category_id,new_name ,new_description):
        connection = get_connection()
        if connection is None:
            return False
        cursor = None
        try:
            cursor = connection.cursor()
            query = """UPDATE categories
                       SET name = %s ,description = %s
                       WHERE id = %s"""
            values = (new_name,new_description,category_id)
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

    def delete(self,category_id):
        connection = get_connection()
        if connection is None:
            return False
        cursor = None
        try:
            cursor = connection.cursor()
            query = "DELETE FROM categories WHERE id = %s"
            value = (category_id,)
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
           
