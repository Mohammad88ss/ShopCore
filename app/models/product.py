class Product:
    def __init__(self ,id , category_id  = None, name = "" , description = "" , price = 0 , stock = 0):
        self.id = id 
        self.category_id = category_id
        self.name = name 
        self.description = description
        self.price = price
        self.stock = stock
        