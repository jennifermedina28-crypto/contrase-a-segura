import random

elementos = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

longitud_de_la_contrasena = int(input("introduca la longitud de la contraseña  "))

contrasena = ""
contrasena_creada = ""

for i in range(longitud_de_la_contrasena):
    contrasena_creada += random.choice(elementos)

contrasena = contrasena_creada
print(contrasena)
