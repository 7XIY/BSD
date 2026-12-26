"""Enquête BSD, Team 23 : identification d'une trace et déchiffrement de Vigenère.

Usage : python enquete.py trace.png empreintes/
Produit : scores.csv, coupable_annote.png, README.md
"""
import sys
from pathlib import Path

import cv2
import numpy as np

SEUIL = 0.60
# Empreintes de même forme (boucle) que la coupable, repérées à l'œil
SOSIES = ["BOULEAU", "BAMBOU"]

MESSAGE = """BWHY GTFIGNQRF PQ TLNKB RZ ZAVJ EBMM ZVAVMI
SWA YIZT UI R'PHSSGS. CI IWQK IEU TIRMEO."""


def score(trace, empreinte):
    """Programme de score fourni dans l'énoncé (inchangé)."""
    t = cv2.resize(trace, None, fx=0.5, fy=0.5)
    e = cv2.resize(empreinte, None, fx=0.5, fy=0.5)
    h, w = t.shape
    meilleur = -1
    for angle in range(-60, 61, 3):
        M = cv2.getRotationMatrix2D((w/2, h/2), angle, 1)
        r = cv2.warpAffine(t, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
        centre = r[h//4:3*h//4, w//4:3*w//4]
        res = cv2.matchTemplate(e, centre, cv2.TM_CCOEFF_NORMED)
        meilleur = max(meilleur, res.max())
    return float(meilleur)


def localiser(trace, empreinte):
    """Même recherche que score(), en gardant l'angle et la position du meilleur."""
    t = cv2.resize(trace, None, fx=0.5, fy=0.5)
    e = cv2.resize(empreinte, None, fx=0.5, fy=0.5)
    h, w = t.shape
    meilleur, angle_max, pos = -1, 0, (0, 0)
    for angle in range(-60, 61, 3):
        M = cv2.getRotationMatrix2D((w/2, h/2), angle, 1)
        r = cv2.warpAffine(t, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
        centre = r[h//4:3*h//4, w//4:3*w//4]
        res = cv2.matchTemplate(e, centre, cv2.TM_CCOEFF_NORMED)
        _, val, _, loc = cv2.minMaxLoc(res)
        if val > meilleur:
            ch, cw = centre.shape
            # centre de la zone trouvée, ramené à l'échelle 1
            meilleur, angle_max = val, angle
            pos = (2 * (loc[0] + cw / 2), 2 * (loc[1] + ch / 2))
    return angle_max, pos


def zone_doigt(trace):
    """Contour (enveloppe convexe) des crêtes, sans le fond gris de la clé."""
    lisse = cv2.GaussianBlur(trace, (0, 0), 2).astype(np.float32)
    moyenne = cv2.blur(lisse, (15, 15))
    ecart = np.sqrt(np.maximum(cv2.blur(lisse ** 2, (15, 15)) - moyenne ** 2, 0))
    masque = np.uint8(ecart > 12) * 255
    masque = cv2.morphologyEx(masque, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    contours, _ = cv2.findContours(masque, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    return cv2.convexHull(max(contours, key=cv2.contourArea))[:, 0].astype(np.float64)


def annoter(trace, empreinte, sortie):
    angle, (cx, cy) = localiser(trace, empreinte)
    h, w = trace.shape
    coins = zone_doigt(trace)
    M = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1)
    coins = cv2.transform(coins[None], M)[0] + [cx - w / 2, cy - h / 2]
    image = cv2.cvtColor(empreinte, cv2.COLOR_GRAY2BGR)
    cv2.polylines(image, [np.int32(coins)], True, (0, 0, 255), 3)
    cv2.circle(image, (int(cx), int(cy)), 5, (0, 0, 255), -1)
    cv2.imwrite(str(sortie), image)
    return angle


def vigenere_dechiffrer(texte, cle):
    """P = (C - K) mod 26. La clé n'avance que sur les lettres."""
    clair, i = [], 0
    for c in texte.upper():
        if "A" <= c <= "Z":
            k = ord(cle[i % len(cle)]) - ord("A")
            clair.append(chr((ord(c) - ord("A") - k) % 26 + ord("A")))
            i += 1
        else:
            clair.append(c)
    return "".join(clair)


def lire(chemin):
    image = cv2.imread(str(chemin), 0)
    if image is None:
        sys.exit(f"Image illisible : {chemin}")
    return image


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    trace = lire(sys.argv[1])
    fichiers = sorted(Path(sys.argv[2]).glob("*.png"))
    if not fichiers:
        sys.exit("Aucune empreinte .png dans le dossier.")

    resultats = sorted(((score(trace, lire(f)), f.stem.upper(), f) for f in fichiers),
                       reverse=True)
    meilleur, cle, fichier = resultats[0]

    Path("scores.csv").write_text(
        "rang,cle,score\n" + "".join(f"{i},{n},{s:.4f}\n"
                                     for i, (s, n, _) in enumerate(resultats, 1)),
        encoding="utf-8")
    for i, (s, n, _) in enumerate(resultats[:5], 1):
        print(f"{i}. {n:<12} {s:.4f}")

    coupable = meilleur > SEUIL
    if coupable:
        angle = annoter(trace, lire(fichier), "coupable_annote.png")
        clair = vigenere_dechiffrer(MESSAGE, cle)
        print(f"\nCoupable : {cle} (score {meilleur:.4f})\n\n{clair}")
    else:
        print(f"\nMeilleur score {meilleur:.4f} <= {SEUIL} : réponse INCONNU")

    ecrire_readme(resultats, coupable, angle if coupable else None,
                  clair if coupable else None)


def ecrire_readme(resultats, coupable, angle, clair):
    s1, n1, _ = resultats[0]
    s2, n2, _ = resultats[1]
    au_dessus = sum(s > SEUIL for s, _, _ in resultats)
    L = ["# Enquête BSD : « L'interro a fuité » (Team 23)", "",
         "## Objectif",
         "Retrouver à qui appartient la trace relevée sur la clé USB, puis déchiffrer",
         "le message (Vigenère) avec la clé du coupable.", "",
         "## Exécution", "```", "pip install opencv-python numpy",
         "python enquete.py trace.png empreintes/", "```", "",
         "## Méthode",
         "1. Lecture de la trace et des empreintes en niveaux de gris.",
         "2. Réduction des images de moitié.",
         "3. Rotation de la trace de -60° à +60° par pas de 3°.",
         "4. Seul le centre de la trace est comparé (le fond gris fausserait le score),",
         "   par corrélation croisée normalisée (`TM_CCOEFF_NORMED`).",
         "5. Le score d'une empreinte est le maximum sur les angles et les positions.", "",
         "## Seuil utilisé",
         f"**{SEUIL:.2f}** (fixé par l'énoncé). Un score au-dessus désigne le coupable ;",
         "sinon la réponse est INCONNU.", "",
         f"## Tableau de tous les scores ({len(resultats)} empreintes)", "",
         "| Rang | Clé (empreinte) | Score | Au-dessus du seuil |",
         "|---:|---|---:|:---:|"]
    L += [f"| {i} | {n} | {s:.4f} | {'oui' if s > SEUIL else 'non'} |"
          for i, (s, n, _) in enumerate(resultats, 1)]
    L += ["", "## Le piège rencontré", ""]
    if coupable:
        scores = {n: v for v, n, _ in resultats}
        sosies = ", ".join(f"{n} ({scores[n]:.4f})" for n in SOSIES if n in scores and n != n1)
        L += ["**Faux jumeau.** À l'œil, plusieurs empreintes se ressemblent : même forme",
              f"en boucle et crêtes orientées de la même façon, par exemple {sosies}.",
              f"Leur score reste très inférieur à celui de {n1} ({s1:.4f}).",
              f"La 2e du classement, {n2}, n'atteint que {s2:.4f} (écart : {s1 - s2:.4f}).",
              "On ne décide donc pas à l'œil : on retient le score le plus élevé, à condition",
              f"qu'il dépasse {SEUIL:.2f}. Empreintes au-dessus du seuil : {au_dessus}.", "",
              "## Résultat",
              f"- Coupable : empreinte **{n1}**, score {s1:.4f}",
              f"- Clé de Vigenère : `{n1}`", "",
              "Message déchiffré :", "```", clair, "```", "",
              "## Bonus : où la trace a été prise",
              f"Rotation retenue : {angle}°. La zone est encadrée en rouge.", "",
              "![Empreinte du coupable annotée](coupable_annote.png)", ""]
    else:
        L += [f"**Faux doigt.** Le meilleur score ({n1}, {s1:.4f}) ne dépasse pas {SEUIL:.2f}.",
              "La trace n'appartient à personne de la liste : on ne force pas",
              "l'identification du plus ressemblant.", "",
              "## Résultat", "Réponse : **INCONNU**", ""]
    Path("README.md").write_text("\n".join(L), encoding="utf-8")


if __name__ == "__main__":
    main()
