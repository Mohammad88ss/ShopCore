from app.database.product_operations import *

products = get_all_products()

print("Products:", products)

if products:

    product_id = products[-1]["id"]

    result = update_product(product_id, 1800, 15)
    print("Update:", result)

    print("After Update:", get_all_products())

    result = delete_product(product_id)
    print("Delete:", result)

    print("Final Products:", get_all_products())

else:
    print("No products found!")