texto = input("Texto: ")
clave = [1,0,1,1]

cifrado = ""
for i in range(len(texto)):
    cifrado += chr(ord(texto[i]) ^ clave[i % len(clave)])

print("Cifrado:", cifrado)

descifrado = ""
for i in range(len(cifrado)):
    descifrado += chr(ord(cifrado[i]) ^ clave[i % len(clave)])

print("Descifrado:", descifrado)