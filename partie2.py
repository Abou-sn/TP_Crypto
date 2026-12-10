from partie1 import *
# Partie 2 : Chiffrement César

def cesar(m : str,k : int) -> str :
    crypted = ""
    for c in m:
        code = chiffre(c)+k
        crypted += lettre(code)
    return crypted

#print(cesar('INFORMATIQUE',3))

def dechiffre_cesar(m : str,k : int) -> str :
    decrypted = ""
    for c in m:
        code = chiffre(c)-k
        decrypted += lettre(code)
    return decrypted

assert dechiffre_cesar(cesar('INFORMATIQUE',3),3) == 'INFORMATIQUE'

def dechiffre_cesar2(c:str , s : chr) -> str :
    k = (chiffre(c[0])-chiffre(s))%26
    return dechiffre_cesar(c,k)

msg = "QKJHUJUSXDYGKUTUTUSXYVVHUCUDJ"
print(dechiffre_cesar2(msg,'A'))

def attaque_cesar(c):
    all_posibility =[]
    for k in range (1,26):
        all_posibility.append(dechiffre_cesar(c,k))

    return all_posibility

msg2='BDQYUQDPQOTURRDQYQZF'
print(attaque_cesar(msg2))