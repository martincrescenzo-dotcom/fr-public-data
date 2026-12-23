# Pauvreté : viser le top 5 % mondial, et ce qu'on sait vraiment des leviers

Objectif de l'auteur, mot pour mot : « la reduction du taux de la population en dessous du seuil de pauvreté ».

**En bref**
- **Cible principale : passer de 18,7 % à 9,9 %** de la population sous un seuil fixe, le même dans tous les pays. C'est le niveau des 7 premiers pays sur 135.
- Un pays comparable a fait un trajet proche : les Pays-Bas, de 15,8 % à 7,8 % entre 2013 et 2021.
- **Aucun levier n'a de preuve causale lue sur le taux de pauvreté français.** Il n'existe que des simulations, et des preuves sur des étapes intermédiaires (recours, emploi, loyers).

## Pourquoi pas simplement « le top 5 % du taux de pauvreté »

Le classement mondial brut du taux relatif ne veut rien dire. Avec l'indicateur de la Banque mondiale (part sous 50 % de la médiane), les premiers pays comprennent l'Inde, le Niger et l'Égypte ; la France est 84e sur 171 ([SI.DST.50MD](https://api.worldbank.org/v2/country/all/indicator/SI.DST.50MD?format=json&per_page=20000)). Deux raisons : un taux relatif mesure l'écart à la médiane du pays, pas le niveau de vie ; et beaucoup de pays mesurent la dépense, d'autres le revenu.

Deux mesures résistent mieux :
- **Seuil fixe commun.** On prend le seuil français de 2023 (60 % de la médiane, 34,33 $ par jour et par personne en parité de pouvoir d'achat) et on l'applique à tous.
- **Seuil relatif, entre pays qui mesurent le revenu.**

## Goals chiffrés

| Goal | France | Cible | Règle | Portée |
|---|---|---|---|---|
| **Principal.** Moins de personnes sous un seuil fixe commun | 18,7 % (2023), 18e | **≤ 9,9 %** | 7 premiers sur 135 (Suisse) | Monde |
| **Principal.** Moins de personnes sous 60 % de la médiane du pays | 18,7 % (2023), 28e | **≤ 11,7 %** | 3 premiers sur 64 (Irlande) | Monde, enquêtes de revenu |
| Garde-fou. Moins d'enfants pauvres | 22,8 % (2025) | **≤ 10,9 %** | 2e sur 36 (Pays-Bas, Norvège) | Europe seulement |
| Garde-fou. Moins de privations sévères | 7,0 % (2025) | **≤ 2,0 %** | 2e sur 34 (Croatie, Pologne) | Europe seulement |
| Garde-fou. Moins de pauvreté ou d'exclusion sociale | 20,8 % (2025) | **≤ 15,0 %** | 2e sur 34 (Pologne) | Europe seulement |

Sources : [Banque mondiale, PIP](https://pip.worldbank.org) pour les deux premiers (recalcul : `top5_monde.py`) ; Eurostat [ilc_li02](https://ec.europa.eu/eurostat/databrowser/view/ilc_li02), [ilc_mdsd11](https://ec.europa.eu/eurostat/databrowser/view/ilc_mdsd11), [ilc_peps01n](https://ec.europa.eu/eurostat/databrowser/view/ilc_peps01n) pour les trois autres. Données relevées le 23 décembre 2026.

**À lire avec ces réserves**
- Les 18,7 % ne contredisent pas les 15,4 % de l'INSEE (2024). La Banque mondiale compte par personne ; l'INSEE corrige de la taille du ménage. Il ne faut jamais mélanger les deux séries.
- Les deux principaux partent du même 18,7 % par construction : le seuil commun est le seuil français.
- 135 pays sur 217 ont une enquête depuis 2018. « Top 5 % mondial » veut dire « parmi les pays mesurés ».
- Pour les trois garde-fous, aucune donnée mondiale n'existe. Ce sont des cibles européennes, pas mondiales.
- Le seuil fixe varie peu dans le classement : relevé de 10 %, la France est 17e sur 134 ; abaissé de 20 %, 19e sur 134.

## Est-ce atteignable ?

**Seuil fixe : oui, c'est arrivé.** Les Pays-Bas sont passés de 15,8 % (2013) à 7,8 % (2021). Une partie de la baisse tombe sur une seule année (11,3 % à 8,1 % entre 2019 et 2020), ce qui peut refléter un changement de mesure. La France, elle, n'a pas bougé : 18,8 % en 2009, 18,7 % en 2023.

**Seuil relatif : très rare.** Sur la série européenne annuelle, la France est à 16,3 % en 2025, et le 2e meilleur pays à 10,9 % (Belgique). Il faudrait −5,4 points, environ 3,6 millions de personnes. Sur 37 pays européens depuis 2003, **seuls deux ont fait mieux en dix ans : la Serbie (−7,1) et la Roumanie (−7,0)**, parties de plus de 25 %. La Belgique a fait −4,1 points, avec une rupture de série. La France va dans l'autre sens : 13,6 % en 2015, 16,3 % en 2025.

**L'engagement européen de la France est déjà loin.** Elle vise 1,1 million de personnes pauvres ou exclues de moins qu'en 2019 d'ici 2030 ([Conseil de l'UE](https://data.consilium.europa.eu/doc/document/ST-15277-2025-ADD-1/fr/pdf)). Leur nombre a augmenté : 11,7 millions en 2019, 13,9 millions en 2025. Il faut donc maintenant environ −3,2 millions.

## Ce qu'on sait des leviers, après le tri

**19 couples levier-étude ont été retirés** sur 81 : études jamais lues dans leur texte, ou revues de second rang lues seulement en résumé. La liste est dans `../data/retraits.jsonl`.

| Levier | Ce qui est établi | Ce qui ne l'est pas |
|---|---|---|
| Aider à remplir la demande pendant un rendez-vous | Essai aléatoire français : +8,2 points de chances de toucher une nouvelle prestation ([texte intégral](https://shs.hal.science/halshs-04720989v1/document)) | Le gain est d'environ **6 € par mois** par rendez-vous, estimation imprécise. Trop peu pour bouger le taux |
| Relever le RSA de 5 % | Simulation : 850 M€, taux −0,1 point, pauvres moins loin du seuil (−0,7 point) ([INSEE](https://www.insee.fr/fr/statistiques/4293656)) | Réactions des ménages |
| Relever les aides au logement de 5 % | Simulation : 770 M€, taux −0,3 point (même source) | Le gain réel : ces aides font monter les loyers, même pour ceux qui ne les touchent pas ([Banque de France](https://www.banque-france.fr/system/files/2023-01/wp886.pdf)), et le taux ne déduit pas le loyer |
| Relever la base des allocations familiales de 5 % | Simulation : 761 M€, taux −0,1 point (même source) | Réactions des ménages |
| Recours complet au RSA et à la prime d'activité | Simulation : −0,7 point ([DREES](https://drees.solidarites-sante.gouv.fr/publications-communique-de-presse/etudes-et-resultats/260506-non-recours-au-rsa-fin-2021)) | Comment y arriver. C'est un plafond, pas un levier |
| Leviers d'emploi (âge de départ, accompagnement, aides à l'embauche) | Effets sur l'emploi | **Aucun effet mesuré sur la pauvreté** |

**Ordre de grandeur du coût.** En prolongeant ces simulations en ligne droite, −5,4 points coûteraient environ 13 Md€ par an avec les seules aides au logement, 41 Md€ avec les allocations familiales, 46 Md€ avec le RSA. Ce calcul est le mien et il est fragile : les simulations portent sur +5 %, leurs effets sont arrondis à 0,1 point, et rien ne dit qu'ils se prolongent.

## Ce qui ferait changer d'avis

- Une étude lue en entier montrant un effet causal sur le taux de pauvreté français.
- Une rupture de série qui expliquerait la baisse néerlandaise : la cible principale perdrait son précédent.
- Un taux calculé **après** loyer : le classement des leviers changerait sans doute.
