# Clase Producto: representa un helado o postre de la heladería
class Producto:
    def __init__(self, nombre, sabor, precio):
        # Atributos del producto
        self.nombre = nombre
        self.sabor = sabor
        self.precio = precio

    # Método: cambia el precio del producto
    def cambiar_precio(self, nuevo_precio):
        self.precio = nuevo_precio

    # Texto con el que se imprime el producto
    def __str__(self):
        return f"{self.nombre} (sabor {self.sabor}) - ${self.precio:.2f}"