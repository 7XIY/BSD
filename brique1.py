"""CryptoBox - brique 1 : Cesar, Substitution, Transposition par colonnes.
Majuscules A-Z uniquement, sans espaces ni accents. Aucune bibliotheque de crypto."""
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# ---------- Cesar ----------
def cesar_chiffrer(m, k):   return "".join(A[(A.index(c) + k) % 26] for c in m)
def cesar_dechiffrer(c, k): return cesar_chiffrer(c, -k)
def cesar_force_brute(c):   return {k: cesar_dechiffrer(c, k) for k in range(1, 26)}

# ---------- Substitution ----------
def sub_chiffrer(m, cle):   return "".join(cle[A.index(c)] for c in m)
def sub_dechiffrer(c, cle): return "".join(A[cle.index(x)] for x in c)

# ---------- Transposition par colonnes ----------
def _ordre(mot):
    """Indices des colonnes dans l'ordre alphabetique du mot-cle (egalites : de gauche a droite)."""
    return sorted(range(len(mot)), key=lambda i: (mot[i], i))

def trans_chiffrer(m, mot):
    n = len(mot)
    m += "X" * (-len(m) % n)
    lignes = [m[i:i + n] for i in range(0, len(m), n)]
    return "".join("".join(l[j] for l in lignes) for j in _ordre(mot))

def trans_dechiffrer(c, mot):
    n = len(mot)
    h = len(c) // n                      # nombre de lignes
    cols = {}
    for rang, j in enumerate(_ordre(mot)):
        cols[j] = c[rang * h:(rang + 1) * h]
    return "".join(cols[j][i] for i in range(h) for j in range(n))

if __name__ == "__main__":
    assert cesar_chiffrer("BONJOUR", 3) == "ERQMRXU"
    assert sub_chiffrer("ATTAQUE", "QWERTYUIOPASDFGHJKLZXCVBNM") == "QZZQJXT"
    assert trans_chiffrer("RENDEZVOUSAMIDI", "PORTE") == "ESIEVMRZANOIDUD"
    assert trans_dechiffrer("ESIEVMRZANOIDUD", "PORTE") == "RENDEZVOUSAMIDI"
    print("Tests OK")
