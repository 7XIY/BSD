# CryptoBox - TP1, brique 1 : César, substitution, transposition

## Lancement (Python 3, aucune installation)
```
python brique1.py                      # tests des exemples du sujet
python challenge1.py                   # résout le challenge (binôme 23)
python main.py cesar chiffrer 3 BONJOUR
python main.py cesar brute ERQMRXU
python main.py sub chiffrer QWERTYUIOPASDFGHJKLZXCVBNM ATTAQUE
python main.py trans chiffrer PORTE RENDEZVOUSAMIDI
```

## Algorithmes (A=0 ... Z=25, aucune bibliothèque de cryptographie)
- **César** : `C = (M + k) mod 26`, déchiffrement `M = (C - k) mod 26`.
  La force brute teste k = 1 à 25 et affiche chaque résultat.
- **Substitution** : la clé est un alphabet de 26 lettres. Chiffrer : la lettre de rang `i`
  devient `cle[i]`. Déchiffrer : on cherche la lettre dans la clé (`cle.index`) et on prend
  la lettre de l'alphabet du même rang.
- **Transposition par colonnes** : on écrit le message en lignes sous le mot-clé (dernière ligne
  complétée par des `X`), puis on lit les colonnes de haut en bas dans l'ordre alphabétique des
  lettres du mot-clé (égalités : de gauche à droite). Pour déchiffrer, on découpe le chiffré en
  colonnes de hauteur `len(chiffré) / len(mot-clé)` et on relit ligne par ligne.

## Challenge (binôme 23)
Chiffré `CMBXCIBMVV`. Ordre de chiffrement : transposition `FLUTE`, substitution, César.
On retire donc César (force brute), puis la substitution, puis la transposition.
Pour k = 1 : `BLAWBHALUU` -> `AXCDAECXSS` -> `CASCADESXX`.
Les 8 premières lettres donnent le flag : **BSD{CASCADES}**.
