from inventory.product import Product
class Supplier:
    def __init__(self,name,contact):
        self._name = name
        self._contact = contact
        self._products = []
    def add_product(self, product):
        if product not in self._products:
            self._products.append(product)
    def get_name(self):
        return self._name

    def get_info(self):
        return f"{self._name}, Contact: {self._contact}, Products supplied: {len(self._products)}"

    def list_products(self):
        for product in self._products:
            print(product.get_info()) 