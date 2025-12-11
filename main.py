# M0: Mini Proyecto - Generador de Contraseñas
import cadena as cdn

# Variables base
mayusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
minusculas = "abcdefghijklmnopqrstuvwxyz"
numeros = "0123456789"
alfanumerico = minusculas + numeros
simbolos = "!@#$%^&*()-_=+[]{};:,.<>/?"

# Entrada de datos
try:
    cantidad_caracteres = int(input("Cantidad total de caracteres: "))
    cantidad_mayusculas = int(input("Cantidad de mayúsculas: "))
    usa_simbolo = input("¿Usa símbolo? (1=Sí / 2=No): ").strip()

    # Validación básica
    if usa_simbolo not in ("1", "2"):
        print("Opción inválida, debe ser 1 o 2.")
        exit()

    cantidad_simbolo = 1 if usa_simbolo == "1" else 0

except ValueError:
    print("Valor incorrecto, se esperaban números.")
    exit()

# Verificar que la suma no supere el total
if cantidad_mayusculas + cantidad_simbolo > cantidad_caracteres:
    print("La suma de mayúsculas y símbolos supera el total de caracteres.")
    exit()

# Cálculo del resto
cantidad_alfanum = cantidad_caracteres - cantidad_mayusculas - cantidad_simbolo

# Generación de segmentos
segmento_alfanum = cdn.generar_clave(alfanumerico, cantidad_alfanum)
segmento_mayus = cdn.generar_clave(mayusculas, cantidad_mayusculas)
segmento_simbolo = cdn.generar_clave(simbolos, cantidad_simbolo)

# Unión y remezcla
cadena_completa = segmento_alfanum + segmento_mayus + segmento_simbolo
clave_generada = cdn.generar_clave(cadena_completa, cantidad_caracteres)

# Salida
print(f"La clave generada es: {clave_generada}")
