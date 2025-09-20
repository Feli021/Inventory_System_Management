from inventory.product import Product

class SchoolSupplies(Product):
    def __init__(self, name, price, quantity):
        super().__init__(name, price, quantity)
    def get_info(self):
        info = f"{super().get_info()}"  
        if self._supplier:
            info += f", Fornecedor: {self._supplier.get_info()}"
        return info 