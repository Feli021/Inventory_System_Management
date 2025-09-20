from inventory.product import Product


class Clothes(Product):
    def __init__(self, name, price, quantity, size, color):
        super().__init__( name, price, quantity)
        self._size = size
        self._color = color
    def get_info(self):
        info = f"{super().get_info()}, size: {self._size}, color: {self._color} "
        if self._supplier:
            info += f", Fornecedor: {self._supplier.get_info()}"
        return info
    