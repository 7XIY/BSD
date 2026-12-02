"""CryptoBox - interface en ligne de commande pour le module Vigenere.

  python main.py chiffrer   CLE FICHIER
  python main.py dechiffrer CLE FICHIER
  python main.py casser     L   FICHIER
  python main.py bonus          FICHIER
"""
import sys
import vigenere as v


def main(args):
    if len(args) == 3 and args[0] in ("chiffrer", "dechiffrer"):
        fonction = v.chiffrer if args[0] == "chiffrer" else v.dechiffrer
        print(fonction(lire(args[2]), args[1]))
    elif len(args) == 3 and args[0] == "casser":
        texte = lire(args[2])
        cle = v.casser(texte, int(args[1]))
        print("Cle trouvee :", cle)
        print(v.dechiffrer(texte, cle))
    elif len(args) == 2 and args[0] == "bonus":
        for longueur, cle, clair in v.essayer_longueurs(lire(args[1])):
            apercu = " ".join(clair.split())[:70]
            print(f"L={longueur:<2} cle={cle:<10} {apercu}")
    else:
        print(__doc__)
        return 1
    return 0


def lire(chemin):
    with open(chemin, encoding="utf-8") as f:
        return f.read().rstrip("\n")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
