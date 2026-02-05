class Recomendacion:
    def __init__(self):
        # usuario conjunto de productos comprados
        # Diccionario clave (nombre usuario) valor (set productos)
        self.user_products = {}

    # Registrar una compra
    def addPurchase(self, usuario, producto):
        # si no existe usuario
        if usuario not in self.user_products:
            # Crea un conjunto vacío para ese usuario
            self.user_products[usuario] = set() # set = conjunto (no permite duplicados)

        # Agrega el producto al conjunto del usuario
        self.user_products[usuario].add(producto)

    # Obtener recomendaciones
    def getRecommendations(self, usuario):
        # Si no existe usuario
        if usuario not in self.user_products:
            # Retorna una lista sin recomendaciones
            return []

        # Obtiene el conjunto de productos que compró este usuario
        productos_usuario = self.user_products[usuario]
        
        # Crea un conjunto vacío para almacenar recomendaciones
        recomendaciones = set()

        # Itera sobre todos los usuarios del sistema
        for otro_usuario, productos_otro in self.user_products.items():
            # Si el otro usuario es el mismo que buscamos
            if otro_usuario == usuario:
                # Salta no compara con el mismo
                continue

            # & es la operación de intersección (productos en común)
            # Si tienen al menos 1 producto en común
            if productos_usuario & productos_otro:
                # - es la diferencia de conjuntos 
                # |= es unión (agrega nuevos productos a recomendaciones)
                # Agregar todos los productos del otro usuario que este NO tiene
                recomendaciones |= (productos_otro - productos_usuario)

        # Convierte el conjunto a lista y retorna
        return list(recomendaciones)

if __name__ == "__main__":
    # Crea una instancia del sistema
    sistema = Recomendacion()


    sistema.addPurchase("Ana", "Laptop")    # Ana compra Laptop
    sistema.addPurchase("Ana", "Mouse")     # Ana compra Mouse


    sistema.addPurchase("Juan", "Laptop")   # Juan compra Laptop
    sistema.addPurchase("Juan", "Teclado")  # Juan compra Teclado

    sistema.addPurchase("Luisa", "Mouse")   # Luisa compra Mouse
    sistema.addPurchase("Luisa", "Monitor") # Luisa compra Monitor

    # Pide recomendaciones para Ana
    print(sistema.getRecommendations("Ana"))
    # Ana compró: {Laptop, Mouse}
    # Juan tiene {Laptop, Teclado} → comparte Laptop → recomienda Teclado
    # Luisa tiene {Mouse, Monitor} → comparte Mouse → recomienda Monitor
    # Posible salida: ['Teclado', 'Monitor']