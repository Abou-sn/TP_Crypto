from partie1 import lettre,chiffre
#Partie 3 Chiffrement Affine

def affine(m : str,a : int, b: int) -> str :
    crypted = ""
    for c in m:
        code = a*chiffre(c)+b
        crypted += lettre(code)
    return crypted

print(affine('CHIFFREMENTAFFINE',7,18))

def inverse_mod(a,b):
    return pow(a,-1,b)

def dechiffre_affine(c:str,a:int,b:int) -> str :
    decrypted = ""
    inverse = inverse_mod(a,26)
    for l in c:
        code = inverse* chiffre(l) -inverse*b
        decrypted += lettre(code)
    return decrypted

msg = affine('CHIFFREMENTAFFINE',7,18)
assert dechiffre_affine(msg,7,18) == 'CHIFFREMENTAFFINE' #Good si pas d'erreur quand on run le code

def affine_cle()