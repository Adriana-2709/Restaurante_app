# Punto de arranque del programa
# Importamos las clases desde sus archivos
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Creamos la heladería
heladeria = Restaurante("Heladería Abby")

# Creamos productos y clientes
producto1 = Producto("Cono simple", "vainilla", 1.50)
producto2 = Producto("Copa de helado", "chocolate", 3.00)
producto3 = Producto("Batido", "fresa", 2.50)
cliente1 = Cliente("Valeria Castro", "0991234567")
cliente2 = Cliente("Antonio Pozo", "0987654321")

# Cambiamos el precio de un producto
producto1.cambiar_precio(1.75)

# Agregamos los objetos al servicio principal
heladeria.agregar_producto(producto1)
heladeria.agregar_producto(producto2)
heladeria.agregar_producto(producto3)
heladeria.registrar_cliente(cliente1)
heladeria.registrar_cliente(cliente2)

# Registramos las compras de los clientes
cliente1.registrar_compra(6)
cliente2.registrar_compra(2)

# Mostramos la información en consola
heladeria.mostrar_productos()
heladeria.mostrar_clientes()
print("Producto más caro:", heladeria.producto_mas_caro())