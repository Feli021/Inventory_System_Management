from inventory.product import Product
from inventory.order import Order


class InventorySystem:
    def __init__(self):
        self._products = []
        self._suppliers = []
    #getters
    def get_products(self):
        return self._products.copy()
   
    def get_suppliers(self):
        return self._suppliers.copy()
   
    # methods for adding products and suppliers
    def add_products(self, product):
        for existing_product in self._products:
            if existing_product.get_name() == product.get_name():
                existing_product.update_stock(product.get_quantity())
                return
        self._products.append(product)


    def add_supplier(self, supplier):
        self._suppliers.append(supplier)


    # List inventory
    def list_inventory(self):
        for product in self._products:
            print(product.get_info())
           
  # method to facilitate the process of placing an order within the inventory system
    def place_order(self,searched_product_name: str, requested_quantity:int):
        searched_product_name = searched_product_name.strip().lower()
        for product in self._products:
            if product.get_name().strip().lower() == searched_product_name:
                order = Order(product, requested_quantity)
                print(order.process())
                return
        print("Product not found")


    # Metodo para consultar a quantidade de um produto buscando pelo nome do produto no estoque
    def get_product_quantity(self, product_name: str):
        product_name = product_name.strip().lower()  # padroniza entrada do usuário
        for product in self._products:
            if product.get_name().strip().lower() == product_name:
                return product.get_quantity()
        return None  # se não encontrar
    # Metodo para buscar o fornecedor pelo nome na lista de fornecedores
    def get_supplier_by_name(self, name):
        for supplier in self._suppliers:
            if supplier.get_name() == name:
                return supplier
        return None
   
    # Método para associar um produto a um fornecedor e o adicionar à lista do fornecedor
    """  def assign_supplier_to_product(self, product_name, supplier):
        for product in self._products:
            if product.get_name() == product_name:
                product.set_supplier(supplier)   # associou o produto ao fornecedor
                supplier.add_product(product)  # adicionou o produto à lista do fornecedor
                print(f"Fornecedor {supplier._name} associado ao produto {product_name}.")
                return
        print("Produto não encontrado.")  
        """ # Esse método só busca o produto pelo nome e o fornecedor pelo objeto, então se você passar a
#referência pro nome e o nome pro objeto, não vai dá certo.


   # Método para associar um produto a um fornecedor e o adicionar à lista do fornecedor, podendo passar como parâmetro
   # tanto o nome do produto e do fornecedor, quanto o objeto do produto e do fornecedor


    def assign_supplier_to_product(self, product_param, supplier_param):
        """
        Associa um produto a um fornecedor.
        Pode receber:
            - product_param: objeto Product ou nome do produto (str)
            - supplier_param: objeto Supplier ou nome do fornecedor (str)
        """


        # 1 Procurar o produto na lista
        if isinstance(product_param, str):
            product = None
            for p in self._products:
                if p.get_name() == product_param:
                    product = p
                    break
            if not product:
                print(f"Produto '{product_param}' não encontrado.")
                return
        else:
            product = product_param


        # 2 Procurar o fornecedor na lista
        if isinstance(supplier_param, str):
            supplier = None
            for s in self._suppliers:
                if s.get_name() == supplier_param:
                    supplier = s
                    break
            if not supplier:
                print(f"Fornecedor '{supplier_param}' não encontrado.")
                return
        else:
            supplier = supplier_param


        # 3 Associar produto ao fornecedor
        product.set_supplier(supplier)


        # 4 Adicionar produto à lista do fornecedor (evitando duplicatas)
        if product not in supplier._products:
            supplier.add_product(product)


        print(f"Fornecedor '{supplier.get_name()}' associado ao produto '{product.get_name()}'.")


