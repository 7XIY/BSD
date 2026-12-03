"""CryptoBox - interface en ligne de commande.

Brique 1 (TP1) : texte passé directement en argument, majuscules A-Z sans espaces
  python main.py cesar chiffrer   K     TEXTE
  python main.py cesar dechiffrer K     TEXTE
  python main.py cesar brute            TEXTE
  python main.py sub   chiffrer   CLE26 TEXTE
  python main.py sub   dechiffrer CLE26 TEXTE
  python main.py trans chiffrer   MOT   TEXTE
  python main.py trans dechiffrer MOT   TEXTE

Vigenère (TP2) : le texte est lu dans un fichier
  python main.py chiffrer   CLE FICHIER
  python main.py dechiffrer CLE FICHIER
  python main.py casser     L   FICHIER
  python main.py bonus          FICHIER
"""
import sys
import brique1 as b
import vigenere as v


def propre(texte):
    """Convention du TP1 : majuscules A-Z uniquement (accents et espaces retires)."""
    t = v.normaliser(texte)
    return "".join(c for c in t if c in b.A)


def brique1(args):
    algo, action = args[0], args[1]
    if algo == "cesar" and action == "brute" and len(args) == 3:
        for k, clair in b.cesar_force_brute(propre(args[2])).items():
            print(f"k={k:2}  {clair}")
    elif algo == "cesar" and action in ("chiffrer", "dechiffrer") and len(args) == 4:
        f = b.cesar_chiffrer if action == "chiffrer" else b.cesar_dechiffrer
        print(f(propre(args[3]), int(args[2])))
    elif algo == "sub" and action in ("chiffrer", "dechiffrer") and len(args) == 4:
        cle = propre(args[2])
        if sorted(cle) != list(b.A):
            raise SystemExit("La cle de substitution doit contenir les 26 lettres, une fois chacune.")
        f = b.sub_chiffrer if action == "chiffrer" else b.sub_dechiffrer
        print(f(propre(args[3]), cle))
    elif algo == "trans" and action in ("chiffrer", "dechiffrer") and len(args) == 4:
        mot, texte = propre(args[2]), propre(args[3])
        if action == "dechiffrer" and len(texte) % len(mot):
            raise SystemExit("Le chiffre doit avoir une longueur multiple de celle du mot-cle.")
        f = b.trans_chiffrer if action == "chiffrer" else b.trans_dechiffrer
        print(f(texte, mot))
    else:
        return False
    return True


def main(args):
    if len(args) >= 2 and args[0] in ("cesar", "sub", "trans"):
        if brique1(args):
            return 0
    elif len(args) == 3 and args[0] in ("chiffrer", "dechiffrer"):
        f = v.chiffrer if args[0] == "chiffrer" else v.dechiffrer
        print(f(lire(args[2]), args[1]))
        return 0
    elif len(args) == 3 and args[0] == "casser":
        texte = lire(args[2])
        cle = v.casser(texte, int(args[1]))
        print("Cle trouvee :", cle)
        print(v.dechiffrer(texte, cle))
        return 0
    elif len(args) == 2 and args[0] == "bonus":
        for longueur, cle, clair in v.essayer_longueurs(lire(args[1])):
            print(f"L={longueur:<2} cle={cle:<10} {' '.join(clair.split())[:70]}")
        return 0
    print(__doc__)
    return 1


def lire(chemin):
    with open(chemin, encoding="utf-8") as f:
        return f.read().rstrip("\n")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
