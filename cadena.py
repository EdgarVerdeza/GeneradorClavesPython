import random

def generar_clave(cadena,cantidad_caracteres):
    clave_generada = "".join(random.choice(cadena) for _ in range(cantidad_caracteres))
    return clave_generada
    