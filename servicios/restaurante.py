# Clase Restaurante: administra los productos y clientes de la heladería
class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []  # lista de objetos Producto
        self.clientes = []   # lista de objetos Cliente

    # Agrega un producto a la lista
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Agrega un cliente a la lista
    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Devuelve el producto con el precio más alto
    def producto_mas_caro(self):
        mas_caro = self.productos[0]
        for producto in self.productos:
            if producto.precio > mas_caro.precio:
                mas_caro = producto
        return mas_caro

    def mostrar_productos(self):
        print(f"--- Productos de {self.nombre} ---")
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        print(f"--- Clientes de {self.nombre} ---")
        for cliente in self.clientes:
            print(cliente)