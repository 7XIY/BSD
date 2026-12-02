"""CryptoBox - Module Vigenere (chiffrement, dechiffrement, casseur).
Aucune bibliotheque de cryptographie : tout est code a la main.
"""
import unicodedata

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def normaliser(texte):
    """Majuscules sans accents ; le reste (espaces, chiffres, ponctuation) est conserve."""
    texte = texte.replace("œ", "oe").replace("Œ", "OE")
    texte = texte.replace("æ", "ae").replace("Æ", "AE")
    # NFD separe la lettre de son accent (categorie 'Mn'), qu'on supprime
    decompose = unicodedata.normalize("NFD", texte)
    sans_accents = "".join(c for c in decompose if unicodedata.category(c) != "Mn")
    return sans_accents.upper()


def nettoyer_cle(cle):
    cle = "".join(c for c in normaliser(cle) if c in ALPHABET)
    if not cle:
        raise ValueError("La cle doit contenir au moins une lettre.")
    return cle


def _vigenere(texte, cle, sens):
    """sens = +1 pour chiffrer, -1 pour dechiffrer."""
    cle = nettoyer_cle(cle)
    resultat = []
    j = 0  # position dans la cle : avance uniquement sur les lettres
    for c in normaliser(texte):
        if c in ALPHABET:
            decalage = ALPHABET.index(cle[j % len(cle)])
            resultat.append(ALPHABET[(ALPHABET.index(c) + sens * decalage) % 26])
            j += 1
        else:
            resultat.append(c)
    return "".join(resultat)


def chiffrer(texte, cle):
    return _vigenere(texte, cle, +1)


def dechiffrer(texte, cle):
    return _vigenere(texte, cle, -1)


def casser(chiffre, longueur):
    """Retrouve la cle (analyse de frequence : lettre dominante de chaque colonne = E)."""
    lettres = [c for c in normaliser(chiffre) if c in ALPHABET]
    if longueur < 1 or longueur > len(lettres):
        raise ValueError("Longueur de cle invalide.")
    cle = ""
    for i in range(longueur):
        colonne = lettres[i::longueur]
        plus_frequente = max(ALPHABET, key=colonne.count)
        decalage = (ALPHABET.index(plus_frequente) - ALPHABET.index("E")) % 26
        cle += ALPHABET[decalage]
    return cle


def essayer_longueurs(chiffre, lmin=2, lmax=10):
    """Longueur inconnue : renvoie (L, cle, texte dechiffre) pour chaque L."""
    essais = []
    for longueur in range(lmin, lmax + 1):
        cle = casser(chiffre, longueur)
        essais.append((longueur, cle, dechiffrer(chiffre, cle)))
    return essais
