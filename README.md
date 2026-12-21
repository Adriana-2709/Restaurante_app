# Sistema de gestión de la Heladería Abby

**Estudiante:** Adriana Abigail Almeida Aguilar

## Descripción del sistema

Sistema básico en Python, desarrollado con Programación Orientada a Objetos, que registra los productos y los clientes de una heladería. Permite cambiar el precio de un producto, registrar las compras de cada cliente, identificar si es cliente frecuente y mostrar toda la información en consola.

## Estructura del proyecto

```
restaurante_app/
├── modelos/
│   ├── cliente.py 
│   └──producto.py
├── servicios/
│   └── restaurante.py
└── main.py
```

- **modelos/producto.py**: clase `Producto` con los atributos `nombre`, `sabor` y `precio`; método `cambiar_precio()` y `__str__()`.
- **modelos/cliente.py**: clase `Cliente` con los atributos `nombre`, `telefono` y `helados_comprados`; métodos `registrar_compra()`, `es_frecuente()` y `__str__()`.
- **servicios/restaurante.py**: clase `Restaurante`, que guarda las listas de productos y clientes; métodos `agregar_producto()`, `registrar_cliente()`, `producto_mas_caro()`, `mostrar_productos()` y `mostrar_clientes()`.
- **main.py**: punto de arranque; importa las clases, crea los objetos, los agrega al servicio y muestra la información.

## Cómo ejecutarlo

```bash
cd restaurante_app
python main.py
```

## Salida esperada

```
--- Productos de Heladería Abby ---
Cono simple (sabor vainilla) - $1.75
Copa de helado (sabor chocolate) - $3.00
Batido (sabor fresa) - $2.50
--- Clientes de Heladería Polo Norte ---
Valeria Castro (Tel: 0991234567) - 6 helados - Cliente frecuente
Antonio Pozo (Tel: 0987654321) - 2 helados - Cliente nuevo
Producto más caro: Copa de helado (sabor chocolate) - $3.00
```

## Reflexión

Modularizar el software significa dividir el programa en partes pequeñas y ordenadas. En este proyecto, los modelos describen los datos (producto y cliente) y el servicio se encarga de administrarlos, de modo que cada archivo tiene una sola responsabilidad. Esto facilita leer el código, encontrar errores y agregar funciones nuevas sin dañar el resto del sistema.
