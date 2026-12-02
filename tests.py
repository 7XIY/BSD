import vigenere as v

assert v.chiffrer("ATTAQUE A L'AUBE", "CLE") == "CEXCBYG L P'CFFG"
assert v.chiffrer("LA CLE, 14H", "TP") == "EP VAX, 14W"
assert v.dechiffrer("CEXCBYG L P'CFFG", "CLE") == "ATTAQUE A L'AUBE"
assert v.dechiffrer("EP VAX, 14W", "TP") == "LA CLE, 14H"
assert v.normaliser("Clé à l'école") == "CLE A L'ECOLE"
print("Tous les tests passent.")
