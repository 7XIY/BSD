"""CryptoBox - brique 3B : empreintes SHA-256 (hashlib)."""
import hashlib


def hash_texte(texte):
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def hash_fichier(chemin):
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(65536), b""):
            h.update(bloc)
    return h.hexdigest()


def comparer_fichiers(chemin1, chemin2):
    """Vrai si les deux fichiers ont la même empreinte (identiques)."""
    return hash_fichier(chemin1) == hash_fichier(chemin2)


def _tests():
    assert hash_texte("abc") == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    assert hash_texte("") == "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
    assert hash_texte("BSD") == "49d9777da612e1f4e9269fa9f93ea324a66f9dcc7722ad812de124ef3f266d93"
    print("SHA-256 : tous les tests passent.")


if __name__ == "__main__":
    _tests()
