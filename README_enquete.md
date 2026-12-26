# Enquête BSD : « L'interro a fuité » (Team 23)

## Objectif
Retrouver à qui appartient la trace relevée sur la clé USB, puis déchiffrer
le message (Vigenère) avec la clé du coupable.

## Exécution
```
pip install opencv-python numpy
python enquete.py trace.png empreintes/
```

## Méthode
1. Lecture de la trace et des empreintes en niveaux de gris.
2. Réduction des images de moitié.
3. Rotation de la trace de -60° à +60° par pas de 3°.
4. Seul le centre de la trace est comparé (le fond gris fausserait le score),
   par corrélation croisée normalisée (`TM_CCOEFF_NORMED`).
5. Le score d'une empreinte est le maximum sur les angles et les positions.

## Seuil utilisé
**0.60** (fixé par l'énoncé). Un score au-dessus désigne le coupable ;
sinon la réponse est INCONNU.

## Tableau de tous les scores (49 empreintes)

| Rang | Clé (empreinte) | Score | Au-dessus du seuil |
|---:|---|---:|:---:|
| 1 | GINGEMBRE | 0.7578 | oui |
| 2 | CUMIN | 0.4301 | non |
| 3 | BOULEAU | 0.4131 | non |
| 4 | BAMBOU | 0.3897 | non |
| 5 | PEUPLIER | 0.3877 | non |
| 6 | TULIPE | 0.3841 | non |
| 7 | MIMOSA | 0.3832 | non |
| 8 | PIVOINE | 0.3601 | non |
| 9 | TILLEUL | 0.3539 | non |
| 10 | GLYCINE | 0.3508 | non |
| 11 | MELEZE | 0.3483 | non |
| 12 | SAFRAN | 0.3475 | non |
| 13 | BASILIC | 0.3459 | non |
| 14 | CITRON | 0.3415 | non |
| 15 | CYPRES | 0.3311 | non |
| 16 | VANILLE | 0.3263 | non |
| 17 | PIMENT | 0.3247 | non |
| 18 | ROMARIN | 0.3188 | non |
| 19 | LILAS | 0.3185 | non |
| 20 | HETRE | 0.3060 | non |
| 21 | CORIANDRE | 0.2957 | non |
| 22 | CERISIER | 0.2943 | non |
| 23 | MUSCADE | 0.2924 | non |
| 24 | FRAMBOISE | 0.2901 | non |
| 25 | MYRTILLE | 0.2858 | non |
| 26 | POIVRIER | 0.2829 | non |
| 27 | ANIS | 0.2730 | non |
| 28 | NOYER | 0.2729 | non |
| 29 | COTON | 0.2713 | non |
| 30 | ORANGER | 0.2699 | non |
| 31 | OLIVIER | 0.2690 | non |
| 32 | NOISETTE | 0.2686 | non |
| 33 | ACACIA | 0.2680 | non |
| 34 | JASMIN | 0.2636 | non |
| 35 | CANNELLE | 0.2630 | non |
| 36 | ERABLE | 0.2619 | non |
| 37 | SEQUOIA | 0.2593 | non |
| 38 | ORCHIDEE | 0.2512 | non |
| 39 | TAMARIN | 0.2501 | non |
| 40 | FIGUIER | 0.2480 | non |
| 41 | FUSAIN | 0.2463 | non |
| 42 | LAVANDE | 0.2422 | non |
| 43 | MENTHE | 0.2407 | non |
| 44 | PLATANE | 0.2392 | non |
| 45 | EBENE | 0.2376 | non |
| 46 | AMANDE | 0.2284 | non |
| 47 | CHENE | 0.2278 | non |
| 48 | PECHER | 0.2189 | non |
| 49 | SAPIN | 0.2084 | non |

## Le piège rencontré

**Faux jumeau.** À l'œil, plusieurs empreintes se ressemblent : même forme
en boucle et crêtes orientées de la même façon, par exemple BOULEAU (0.4131), BAMBOU (0.3897).
Leur score reste très inférieur à celui de GINGEMBRE (0.7578).
La 2e du classement, CUMIN, n'atteint que 0.4301 (écart : 0.3277).
On ne décide donc pas à l'œil : on retient le score le plus élevé, à condition
qu'il dépasse 0.60. Empreintes au-dessus du seuil : 1.

## Résultat
- Coupable : empreinte **GINGEMBRE**, score 0.7578
- Clé de Vigenère : `GINGEMBRE`

Message déchiffré :
```
VOUS CHERCHIEZ LE SUJET ET VOUS AVEZ TROUVE
MON SENS DE L'HUMOUR. LE CODE EST CELERI.
```

## Bonus : où la trace a été prise
Rotation retenue : 21°. La zone est encadrée en rouge.

![Empreinte du coupable annotée](coupable_annote.png)
