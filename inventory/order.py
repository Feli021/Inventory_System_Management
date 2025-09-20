from inventory.product import Product

class Order:
    def __init__(self, product: Product, order_quantity: int):
        self._product = product
        self._order_quantity = order_quantity
    
    #getters
    def get_product(self):
        return self._product
    def get_order_quantity(self):
        return self._order_quantity 
    #setters
    def set_order_quantity(self, new_quantity:int):
        if new_quantity > 0:
            self._order_quantity += new_quantity
        else:
            print("The order quantity must be greater than zero.") 
    #Processa o pedido:
    def process(self):
        if self._product.get_quantity() >= self._order_quantity:
            self._product.update_stock(-self._order_quantity)
            return f"Order successful: {self._order_quantity} x {self._product.get_name()}"
        else:
            return f"Not enough stock for {self._product.get_name()}"

        