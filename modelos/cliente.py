# Clase Cliente: representa a una persona que compra en la heladería
class Cliente:
    def __init__(self, nombre, telefono):
        # Atributos del cliente
        self.nombre = nombre
        self.telefono = telefono
        self.helados_comprados = 0  # empieza en cero

    # Método: suma la cantidad de helados que compró
    def registrar_compra(self, cantidad):
        self.helados_comprados += cantidad

    # Método: es cliente frecuente si compró 5 helados o más
    def es_frecuente(self):
        return self.helados_comprados >= 5

    def __str__(self):
        tipo = "frecuente" if self.es_frecuente() else "nuevo"
        return f"{self.nombre} (Tel: {self.telefono}) - {self.helados_comprados} helados - Cliente {tipo}"