from partie1 import *

def cesar(m : str,k : int) -> str :
    crypted = ""
    for c in m:
        code = chiffre(c)+k
        crypted += lettre(code)
    return crypted

print(cesar('INFORMATIQUE',3))

def dechiffre_cesar(m : str,k : int) -> str :
    decrypted = ""
    for c in m:
        code = chiffre(c)-k
        decrypted += lettre(code)
    return decrypted

assert dechiffre_cesar(cesar('INFORMATIQUE',3),3) == 'INFORMATIQUE'

