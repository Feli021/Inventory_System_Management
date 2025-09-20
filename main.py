from inventory.inventory_system import InventorySystem
from inventory.eletronic import Eletronic
from inventory.clothes import Clothes
from inventory.school_supplies import SchoolSupplies
from inventory.supplier import Supplier

def main():
    system = InventorySystem()

    # Criar fornecedores
    supplier1 = Supplier("Amanco", "1111-2222")
    supplier2 = Supplier("Apple", "2222-1111")
    system.add_supplier(supplier1)
    system.add_supplier(supplier2)

    # Criar produtos
    p1 = Clothes("Blusa NBA", 300, 5, "M", "Azul")
    p2 = Eletronic("Iphone 12", 3000, 3, 1)
    p3 = SchoolSupplies("Caderno", 50, 10)
    system.add_products(p1)
    system.add_products(p2)
    system.add_products(p3)

    # Agora sim, fazer pedidos
    system.place_order("Iphone 12", 1)
    system.place_order("Blusa NBA", 2)

    system.list_inventory()

    # Criando pedidos pelo inventory system controller
    system.place_order("Iphone 12", 1)
    qtd = system.get_product_quantity("Iphone 12")
    print(qtd)
    system.place_order("blusa nba", 2)
    qtd2 = system.get_product_quantity("Blusa NBA")
    print(qtd2)
    system.place_order("caderno", 8)
    print(system.get_product_quantity("caderno"))

    system.list_inventory()
   


if __name__ == "__main__":
    main()
