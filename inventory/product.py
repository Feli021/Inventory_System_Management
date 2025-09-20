
class Product:
    def __init__(self, name, price, stock_quantity):
        self._name = name
        self._price = price
        self._stock_quantity = stock_quantity
        self._supplier = None

    # Getters
    def get_name(self):
        return self._name

    def get_price(self):
        return self._price

    def get_quantity(self):
        return self._stock_quantity
    
    def get_supplier(self):
        return self._supplier

    # Setters
    def set_name(self, new_name):
        if new_name:  
            self._name = new_name

    def set_price(self, new_price):
        if new_price >= 0:  
            self._price = new_price
        else:
            print("Preço inválido! Deve ser maior ou igual a zero.")

    def set_stock_quantity(self, new_quantity):
        if new_quantity >= 0:  
            self._stock_quantity = new_quantity
    
    def set_supplier(self, supplier):
        self._supplier = supplier
    

    # Atualizar estoque
    def update_stock(self, amount):
        if self._stock_quantity + amount >= 0:
            self._stock_quantity += amount
        else:
            print("Estoque insuficiente para remover essa quantidade.")

    # Exibir informações
    def get_info(self):
        info = f"{self._name}, {self._price} reais, ({self._stock_quantity} in stock)"
        if self._supplier:
            info += f", Fornecedor: {self._supplier.get_info()}"
        return info