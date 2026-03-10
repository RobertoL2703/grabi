from entidades.envio_terrestre import EnvioTerrestre

et = EnvioTerrestre(
    "Juanito Hernandez",
    "Calle 10 colonia centro, Guaymas, Sonora",
    12.5,
    1393,
    1450
)

total = et.calcular_costo()
print(total)