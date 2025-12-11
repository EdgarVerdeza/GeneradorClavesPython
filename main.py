# M0: Mini Proyecto - Generador de Contraseñas
# importo modulo con clase de generar mi clave
import cadena as cdn

# Variables
mayusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
minusculas = "abcdefghijklmnopqrstuvwxyz"
numeros = "0123456789"
alfanumerico = minusculas+numeros
simbolos = "!@#$%^&*()-_=+[]{};:,.<>/?"
cantidad_simbolo = 0

#Entrada de Datos
cantidad_caracteres = int(input("Cantidad de Caracteres a Generar: "))
cantidad_mayusculas = int(input("Cantidad de Caracteres Mayusculas a Generar: "))
utiliza_simbolo = bool(input("Utiliza simbolo, ej:(1=Si / 2=No ): "))

if utiliza_simbolo:
    cantidad_simbolo =  1

# Proceso 
# Calcula cantidad de Caracteres
numero_caracteres = cantidad_caracteres - cantidad_mayusculas - cantidad_simbolo

# Generacion de cadenas
cadena_caracteres_alfanumerico = cdn.generar_clave(alfanumerico,numero_caracteres)
cadena_caracteres_mayuscula = cdn.generar_clave(mayusculas,cantidad_mayusculas)
cadena_simbolo = cdn.generar_clave(simbolos,cantidad_simbolo)
cadena_completa = cadena_caracteres_alfanumerico+cadena_caracteres_mayuscula+cadena_simbolo

Clave_generada = cdn.generar_clave(cadena_completa,cantidad_caracteres)

# Clave Generada - Salida de Datos
print(f"La clave generada es: {Clave_generada}")



