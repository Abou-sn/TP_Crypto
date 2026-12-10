# Partie 1 Introduction
def lettre(i :int) -> str :
    """
    Prend en argument un entier et renvoie le
    caractère correspondant
    :param i : le code de la lettre à renvoyer
    :return: la lettre du code correspondant
    """
    alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    return alphabet[i % len(alphabet)]

def chiffre(s : str) -> int :
    """
    Prend en argument un
    caractère et renvoie un entier selon la correspondance
    :param s: la lettre dont on renvoie le code
    :return: le code correspondant
    """
    alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    if s.islower():
        s=s.upper() #Pour si on entre par mégarde une lettre minuscule
    return alphabet.index(s)

def test_function() :
    assert lettre(0) == 'A'
    assert lettre(1) == 'B'
    assert lettre(25) == 'Z'
    assert lettre(26) == 'A' #Test du modulo
    assert lettre(26) != 'B',"Erreur "
    assert chiffre('Z') == 25
    assert chiffre('A') == 0
    assert chiffre('B') == 1
    assert chiffre('z') == 25
    assert chiffre('a') == 0
test_function()

