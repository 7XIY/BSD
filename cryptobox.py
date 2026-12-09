"""CryptoBox - TP3 : menu en ligne de commande (RSA jouet + SHA-256 + challenge)."""
import hashlib
import itertools
import string

import rsa_jouet as rsa
import sha256_outil as sha


def lire_nombres(texte):
    return [int(x) for x in texte.replace(",", " ").split()]


def menu_rsa():
    print("\n-- RSA jouet --")
    print("1) Fabriquer des clés  2) Chiffrer un mot  3) Déchiffrer  4) Casser RSA")
    choix = input("Choix : ").strip()
    try:
        if choix == "1":
            p, q, e = int(input("p : ")), int(input("q : ")), int(input("e : "))
            n, phi, d = rsa.fabriquer_cles(p, q, e)
            print(f"n = {n}, phi = {phi}, d = {d}")
            print(f"Clé publique (n, e) = ({n}, {e}) ; clé privée (n, d) = ({n}, {d})")
        elif choix == "2":
            mot = input("Mot : ")
            e, n = int(input("e : ")), int(input("n : "))
            print(*rsa.chiffrer_mot(mot, e, n))
        elif choix == "3":
            nombres = lire_nombres(input("Nombres chiffrés : "))
            d, n = int(input("d : ")), int(input("n : "))
            print(rsa.dechiffrer_mot(nombres, d, n))
        elif choix == "4":
            n, e = int(input("n : ")), int(input("e : "))
            nombres = lire_nombres(input("Nombres chiffrés : "))
            p, q, phi, d, mot = rsa.casser_rsa(n, e, nombres)
            print(f"p = {p}, q = {q}, phi = {phi}, d = {d}")
            print("Mot :", mot)
    except ValueError as err:
        print("Erreur :", err)


def menu_sha():
    print("\n-- SHA-256 --")
    print("1) Texte  2) Fichier  3) Comparer deux fichiers  4) Retrouver un mot de passe (4 lettres)")
    choix = input("Choix : ").strip()
    try:
        if choix == "1":
            print(sha.hash_texte(input("Texte : ")))
        elif choix == "2":
            print(sha.hash_fichier(input("Chemin : ")))
        elif choix == "3":
            a, b = input("Fichier 1 : "), input("Fichier 2 : ")
            print("Identiques" if sha.comparer_fichiers(a, b) else "Modifiés (différents)")
        elif choix == "4":
            cible = input("Empreinte : ").strip().lower()
            for t in itertools.product(string.ascii_uppercase, repeat=4):
                mot = "".join(t)
                if hashlib.sha256(mot.encode()).hexdigest() == cible:
                    print("Mot de passe trouvé :", mot)
                    return
            print("Aucun mot de passe trouvé.")
    except OSError as err:
        print("Erreur fichier :", err)


def main():
    while True:
        print("\n=== CryptoBox ===\n1) RSA jouet\n2) SHA-256\n3) Quitter")
        c = input("Choix : ").strip()
        if c == "1":
            menu_rsa()
        elif c == "2":
            menu_sha()
        elif c == "3":
            break


if __name__ == "__main__":
    main()
