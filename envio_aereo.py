class envioAereo:

    def __init__(self, nombre, direccion, peso, origen, destino):
        self.nombre = nombre
        self.direccion = direccion
        self.peso = peso
        self.origen = origen
        self.destino = destino

    def calcular_costo(self):
        distancia = self.destino - self.origen
        tarifa = 2.0   # tarifa aérea (más cara)
        costo = self.peso * distancia * tarifa
        return costo