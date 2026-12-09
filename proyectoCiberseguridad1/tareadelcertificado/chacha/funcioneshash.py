import hashlib

texto = "prueba de hash"
hash_fijo = hashlib.sha1(texto.encode("UTF-8")).hexdigest()
print("Texto original:", texto)
print("Hash SHA1:", hash_fijo)
hash_fijo2 = hashlib.sha256(texto.encode("UTF-8")).hexdigest()
print("Hash sha256", hash_fijo2)

with open("aplicaciones.png", "rb") as file: 
    aplicaciones = file.read()
    hash_aplicaciones = hashlib.sha256(aplicaciones).hexdigest()
    file.close()
print("Hash SHA256 de aplicaciones.png", hash_aplicaciones)

