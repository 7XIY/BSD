# CryptoBox - TP2, Challenge 1 : Vigenère

## Lancement
Python 3, aucune installation (seul `unicodedata`, pour retirer les accents).

```
python tests.py
python main.py dechiffrer GKSIVSQ textes/flag_vigenere.txt
python main.py chiffrer   CLE     mon_texte.txt
python main.py casser     8       textes/flag_casseur.txt
python main.py bonus              textes/bonus.txt
```

## Organisation
| Fichier | Rôle |
|---|---|
| `vigenere.py` | normalisation, chiffrement, déchiffrement, casseur |
| `main.py` | interface en ligne de commande |
| `tests.py` | exemples du sujet |
| `textes/` | les trois chiffrés du groupe 23 |

## Partie A : Vigenère
**Normalisation** (`normaliser`) : la forme Unicode NFD sépare chaque lettre de son accent ;
on supprime les accents puis on passe en majuscules (`œ` devient `OE`).

**Chiffrement** : chaque lettre vaut un rang (A=0 ... Z=25).
- chiffrement : `C = (P + K) mod 26`
- déchiffrement : `P = (C - K) mod 26`

Les deux sens partagent la fonction `_vigenere` (paramètre `sens` = +1 ou -1).
L'indice de clé `j` n'augmente que sur une lettre : espaces, chiffres et ponctuation
sont recopiés sans consommer de lettre de clé.

Exemple (clé `TP`) : L+T=E, A+P=P, C+T=V, L+P=A, E+T=X, donc `LA CLE` donne `EP VAX`.

## Partie B : casseur
1. Garder seulement les lettres du chiffré.
2. Découper en L colonnes (`lettres[i::L]`). Une colonne est entièrement décalée par la
   même lettre de clé : c'est un simple chiffre de César.
3. Prendre la lettre la plus fréquente de la colonne : elle correspond à E.
4. `décalage = (lettre - E) mod 26` ; la lettre de clé est celle de ce rang.
5. Assembler les L lettres, puis déchiffrer pour vérifier.

**Longueur inconnue** (`essayer_longueurs`) : on essaie L = 2 à 10, on affiche le début de
chaque déchiffrement et on retient à l'oeil **la plus petite longueur lisible**.
Les multiples de la bonne longueur donnent la même clé répétée (ici L=8 répète L=4).

**Limites** : la méthode suppose un texte français assez long, pour que E domine dans
chaque colonne. Sur un texte court, ou pauvre en E, certaines lettres de clé peuvent être
fausses. En cas d'égalité, la première lettre dans l'ordre alphabétique est choisie.

## Résultats (sorties du programme)
```
$ python main.py dechiffrer GKSIVSQ textes/flag_vigenere.txt
KHISARXZ

$ python main.py casser 8 textes/flag_casseur.txt
Cle trouvee : QEPFONNL
LORSQU'UN ORDINATEUR PORTABLE EST VOLE, LA PERTE DU MATERIEL EST
RAREMENT LE PLUS GRAVE. LE VRAI DANGER SE TROUVE DANS LES
FICHIERS : DOCUMENTS DE TRAVAIL, PHOTOS, MESSAGES, MOTS DE PASSE
[...]

$ python main.py bonus textes/bonus.txt
L=2  cle=ZN         APRBENFBE A RBOGTKMMGB REUCEMDVE BGKUCQEP A N'KPPTONTKCSAIO D'UPO LAPQ
L=3  cle=NBN        MBDBCNRNQ A PBASFKKMSN DESCQYPVC BSWGCOEB M Z'KNPFAZTICEMUO B'UBA XANQ
L=4  cle=ZNBX       APPRENDRE A PROGRAMMER RESSEMBLE BEAUCOUP A L'APPRENTISSAGE D'UNE LANG
L=5  cle=NBXNN      MBTBQNDRQ A DNQGFKKCSB DQWCQMBLQ BSWWCCEN Q Z'KBBVOZTISEAUA F'UBO JQBQ
L=6  cle=ZXZNBN     AFRBCNFRE A PBOWTKKMGR RESCECDVC BGAUCOEP Q N'KNPTENTICSQIO B'UPE LANQ
L=7  cle=BBNNNXN    YBDBQDRNC A DBQGRWYMSR DQSCQMFVC NSKGSCQN A Z'KRPRAZTWSEMGO P'URO JMBQ
L=8  cle=ZNBXZNBX   APPRENDRE A PROGRAMMER RESSEMBLE BEAUCOUP A L'APPRENTISSAGE D'UNE LANG
L=9  cle=BBBNBNNXB  YBPBCNRRC M PNASFKOYEN PESCQCBHC NSWGCSQN M L'KNPFELFIOEMUO F'GNA JANQ
L=10 cle=BXZNZNBXZN YFRBENDRE A PROGTKKCGB PUUCEMBLE BEAUCQEN Q N'KNFTONTISSAGE D'UPO JQPQ
```
