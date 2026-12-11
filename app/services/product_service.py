from app.repositories.product_repository import ProductRepository
from decimal import Decimal

class ProductService:
    def __init__(self):
        self.repository = ProductRepository()
    def create_product(self ,product):
        if isinstance(product.name, str) == False:
            return False
        if product.name.strip() == "":
            return False

        if isinstance(product.price , Decimal) == False:
            return False
        if product.price < 0:
            return False

        if isinstance(product.stock , int) == False:
            return False
        if isinstance(product.stock, bool):
            return False
        if product.stock < 0 :
            return False

        return self.repository.create(product)

    def update_product(self, product_id , new_price ,new_stock):
        if isinstance(product_id, int ) == False:
            return False
        if isinstance(product_id,bool) == True:
            return False
        if product_id <= 0:
            return False
        if isinstance(new_price, Decimal) == False:
            return False
        if new_price < 0 :
            return False
        if isinstance(new_stock, int) == False:
            return False
        if isinstance(new_stock , bool) == True:
            return False
        if new_stock < 0:
            return False
        return self.repository.update(product_id , new_price , new_stock)

    def delete_product(self , product_id ):
        if isinstance(product_id ,int) == False:
            return False
        if isinstance(product_id , bool) == True:
            return False
        if product_id <= 0:
            return False
        return self.repository.delete(product_id)




