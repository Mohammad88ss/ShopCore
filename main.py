from decimal import Decimal
from app.services.product_service import ProductService
from app.repositories.product_repository import ProductRepository
from app.models.product import Product


service = ProductService()
repository = ProductRepository()


test_product = Product(
    None,
    None,
    "Temporary Delete Test",
    "Product for testing delete operation",
    Decimal("25.00"),
    5
)

service.create_product(test_product)

products = repository.get_all()

for product in products:
    if product["name"] == "Temporary Delete Test":
        test_id = product["id"]
        break

print("Test Product ID:", test_id)
print("Delete Result:", service.delete_product(test_id))
print("Product After Delete:", repository.get_by_id(test_id))