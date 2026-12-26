"""Challenge du TP1 (binome 23) : message a trois couches, resolu avec brique1.py.

Chiffrement : 1) transposition FLUTE, 2) substitution, 3) Cesar (k inconnu).
Dechiffrement : on retire la couche 3, puis 2, puis 1.
"""
import brique1 as b

MESSAGE = "CMBXCIBMVV"
CLE_SUB = "BVAWHCZINREKYDQFOXUSPJMLTG"
MOT_TRANS = "FLUTE"

for k, apres_cesar in b.cesar_force_brute(MESSAGE).items():   # couche 3
    apres_sub = b.sub_dechiffrer(apres_cesar, CLE_SUB)          # couche 2
    clair = b.trans_dechiffrer(apres_sub, MOT_TRANS)            # couche 1
    print(f"k={k:2}  {apres_cesar} -> {apres_sub} -> {clair}")
# Seule la ligne k=1 est lisible : CASCADESXX. Flag = 8 premieres lettres.
