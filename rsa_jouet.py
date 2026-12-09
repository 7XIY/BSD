"""CryptoBox - brique 3A : RSA jouet (sans bibliothèque RSA, sans pow(m, e, n))."""


def puissance_mod(m, e, n):
    """Calcule (m ** e) mod n : r = 1, puis e fois r = (r * m) mod n."""
    r = 1
    for _ in range(e):
        r = (r * m) % n
    return r


def verifier_e(e, phi):
    """Vrai si aucun nombre de 2 à e ne divise à la fois e et phi."""
    for k in range(2, e + 1):
        if e % k == 0 and phi % k == 0:
            return False
    return True


def trouver_d(e, phi):
    """Essaie d = 1, 2, 3... jusqu'à (e * d) mod phi == 1."""
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d
    return None


def fabriquer_cles(p, q, e):
    """Retourne (n, phi, d). Lève ValueError si les paramètres sont invalides."""
    n = p * q
    if n <= 25:
        raise ValueError("Il faut n > 25.")
    phi = (p - 1) * (q - 1)
    if not verifier_e(e, phi):
        raise ValueError("e n'est pas premier avec phi : choisissez un autre e.")
    d = trouver_d(e, phi)
    if d is None:
        raise ValueError("Aucun d trouvé.")
    return n, phi, d


def chiffrer(m, e, n):
    return puissance_mod(m, e, n)


def dechiffrer(c, d, n):
    return puissance_mod(c, d, n)


def mot_vers_nombres(mot):
    """A = 0 ... Z = 25."""
    return [ord(ch) - ord("A") for ch in mot.upper() if "A" <= ch.upper() <= "Z"]


def nombres_vers_mot(nombres):
    return "".join(chr(x + ord("A")) for x in nombres)


def chiffrer_mot(mot, e, n):
    return [chiffrer(x, e, n) for x in mot_vers_nombres(mot)]


def dechiffrer_mot(nombres, d, n):
    return nombres_vers_mot([dechiffrer(c, d, n) for c in nombres])


def casser_rsa(n, e, chiffre):
    """Casse RSA : cherche p et q en testant les diviseurs 2, 3, 4... de n."""
    p = None
    for k in range(2, n):
        if n % k == 0:
            p = k
            break
    if p is None:
        raise ValueError("n n'a pas de diviseur : n est premier.")
    q = n // p
    phi = (p - 1) * (q - 1)
    d = trouver_d(e, phi)
    return p, q, phi, d, dechiffrer_mot(chiffre, d, n)


def _tests():
    n, phi, d = fabriquer_cles(5, 11, 3)
    assert (n, phi, d) == (55, 40, 27)
    assert chiffrer(9, 3, 55) == 14 and dechiffrer(14, 27, 55) == 9
    assert chiffrer_mot("BSD", 3, 55) == [1, 2, 27]
    n, phi, d = fabriquer_cles(61, 53, 17)
    assert n == 3233 and d == 2753
    assert chiffrer(65, 17, 3233) == 2790
    print("RSA : tous les tests passent.")


if __name__ == "__main__":
    _tests()
