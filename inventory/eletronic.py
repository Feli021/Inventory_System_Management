from inventory.product import Product # traz a classe 'Product' para o seu arquivo.

class Eletronic(Product):
    def __init__(self, name, price, quantity, warranty):   # A herança faz com que a subclasse tenha acesso a todos os métodos e atributos (não privados) da classe pai.
        super().__init__(name, price, quantity)   # Chama o construtor da classe pai para inicializar os atributos herdados.
        self._warranty = warranty
    def get_info(self):
        info = f"{super().get_info()}, Warranty: {self._warranty} year(s)"
        if self._supplier:
            info += f", Fornecedor: {self._supplier.get_info()}"
        return info 
    
