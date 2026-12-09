# CryptoBox – TP3 : RSA jouet et empreintes SHA-256

Binôme : Mohamed Yasser Mokhtari et Mohamed Islam Betouche — Groupe 23

## Flags

| Question | Flag |
|---|---|
| Flag RSA | `BSD{PGGCTCXS}` |
| Flag casse RSA | `BSD{QRYVHUUJ}` |
| Bonus mot de passe | `BSD{BDNI}` |

## Lancer l'outil

Python 3, aucune dépendance à installer.

```bash
python cryptobox.py     # menu interactif (RSA, SHA-256, casse, mot de passe)
python rsa_jouet.py     # tests de la partie A
python sha256_outil.py  # tests de la partie B
python challenge.py     # résout le challenge du groupe 23
```

## Organisation du code

- `rsa_jouet.py` : partie A (RSA fait main)
- `sha256_outil.py` : partie B (hashlib)
- `cryptobox.py` : interface en menu
- `challenge.py` : résolution des trois questions du challenge

## Partie A – RSA jouet

**Clés.** `n = p × q`, `φ = (p−1)(q−1)`. `verifier_e` refuse e si un nombre de 2 à e divise à la fois e et φ. `trouver_d` essaie d = 1, 2, 3… jusqu'à `(e × d) mod φ = 1`.

**Puissance modulaire.** Sans `pow(m, e, n)` : `r = 1`, puis e fois `r = (r × m) mod n`. On ne garde que le reste à chaque étape, donc les nombres restent petits.

**Chiffrer / déchiffrer.** `c = m^e mod n` et `m = c^d mod n`. Les mots sont convertis lettre par lettre (A = 0 … Z = 25), chaque lettre est chiffrée seule. Il faut n > 25.

**Casse RSA.** On cherche le plus petit diviseur p de n (2, 3, 4…), puis `q = n / p`, `φ`, `d`, et on déchiffre. Cela marche car n est petit : sur un vrai RSA (n de plusieurs centaines de chiffres), cette recherche est impossible. C'est la difficulté de factoriser n qui fait la sécurité.

**Tests passés** : (5, 11, 3) → n = 55, φ = 40, d = 27 ; 9 → 14 → 9 ; BSD → 1 2 27 ; (61, 53, 17) → n = 3233, d = 2753 ; 65 → 2790.

## Partie B – SHA-256

`hashlib.sha256` : empreinte d'un texte (UTF-8), d'un fichier (lu par blocs de 64 Ko pour supporter les gros fichiers), et comparaison de deux fichiers (même empreinte = identiques, sinon modifiés). Une modification d'un seul bit change complètement l'empreinte.

**Tests passés** : `abc`, texte vide et `BSD` donnent les empreintes attendues.

## Challenge (groupe 23)

- **Flag RSA** : n = 7661, d = 6137, on déchiffre chaque nombre avec `puissance_mod(c, d, n)`.
- **Flag casse RSA** : n = 7031 = 79 × 89, φ = 6864, d = 5249, puis déchiffrement.
- **Bonus** : force brute de AAAA à ZZZZ (26⁴ = 456 976 essais) : on garde le mot dont le SHA-256 vaut l'empreinte du sujet. Un mot de passe court est donc cassé en quelques secondes ; on ajoute du sel et des mots de passe longs pour s'en protéger.

## Captures d'écran

(Ajouter ici 2-3 captures de `python cryptobox.py` et `python challenge.py`.)
