"""Résolution du challenge du groupe 23 (utilise nos modules)."""
import hashlib
import itertools
import string

import rsa_jouet as rsa

# Flag RSA : clé privée connue
n, d = 7661, 6137
c = [2003, 5994, 5994, 835, 5948, 835, 5294, 7053]
print("Flag RSA        :", rsa.dechiffrer_mot(c, d, n))

# Flag casse RSA : clé publique seulement
n, e = 7031, 17
c = [1606, 1088, 56, 2274, 3316, 427, 427, 4753]
p, q, phi, d, mot = rsa.casser_rsa(n, e, c)
print(f"Flag casse RSA  : {mot}  (p={p}, q={q}, phi={phi}, d={d})")

# Bonus : force brute sur 4 lettres majuscules
cible = "38ff47b720aeb5af9dc5d5cf48a60c2e9c5fcd10fd6039a51ceaffd59b9b0f16"
for t in itertools.product(string.ascii_uppercase, repeat=4):
    m = "".join(t)
    if hashlib.sha256(m.encode()).hexdigest() == cible:
        print("Bonus mot de passe:", m)
        break
