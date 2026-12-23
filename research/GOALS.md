# Les Goals chiffrés, sur une page

Règle : la cible est le niveau atteint par le **top 5 % des pays**, là où une comparaison honnête existe. Sinon, il n'y a pas de chiffre, et la raison est donnée. Données relevées le 23 décembre 2026.

## Comparaison mondiale

| Objectif | Ce qu'on mesure | France | Cible | Rang de la France | Ce qu'il faut savoir |
|---|---|---|---|---|---|
| Santé | Années de vie en bonne santé (OMS, 2023) | 70,0 ans | **70,8** | 16e sur 185 | Presque atteint. L'écart est plus petit que l'incertitude de la mesure (66,3 à 73,3) |
| Pauvreté | Personnes sous un seuil fixe commun (2023) | 18,7 % | **9,9 %** | 18e sur 135 | Aucun progrès en France depuis 2009 ; les Pays-Bas ont fait un trajet proche |
| Pauvreté | Personnes sous 60 % de la médiane du pays (2023) | 18,7 % | **11,7 %** | 28e sur 64 | Très rare d'y arriver en dix ans |
| Pouvoir d'achat | Niveau de vie du ménage du milieu, à prix égaux (2023) | 57,2 $ par jour | **69,1 $** | 14e sur 134 | +21 %. Au rythme de 2008-2023, il faudrait environ 46 ans |
| Espaces verts | Habitants à 400 m à pied d'un espace public ouvert (2020) | 73,2 % | **90,8 %** | 20e sur 103 | Estimations de l'ONU ; les places comptent aussi, pas seulement les parcs |
| Bonheur | Note donnée à sa vie, sur 10 (2023-2025) | 6,6 | **7,2** | 35e sur 147 | En légère baisse : 6,7 en 2011. Sur 37 pays partis d'au moins 6,3, aucun n'a gagné autant (+0,6) en dix ans ; le record est +0,44 |

Sources : [OMS](https://www.who.int/data/gho/data/indicators/indicator-details/GHO/gho-ghe-hale-healthy-life-expectancy-at-birth) ; [Banque mondiale, PIP](https://pip.worldbank.org) ; [ONU, indicateur 11.7.1](https://unstats.un.org/sdgapi/v1/sdg/Series/Data?seriesCode=EN_ACS_URB_OPENSP&pageSize=100) ; [World Happiness Report 2026](https://files.worldhappiness.report/WHR26.pdf). Recalcul : `03-pauvrete/top5_monde.py` et `top5_autres_objectifs.py`.

## Comparaison européenne seulement

Ces cibles sont celles du deuxième meilleur pays. Ce ne sont pas des cibles mondiales.

| Objectif | Ce qu'on mesure | France | Cible |
|---|---|---|---|
| Pauvreté | Enfants pauvres (2025) | 22,8 % | **10,9 %** |
| Pauvreté | Privation sévère (2025) | 7,0 % | **2,0 %** |
| Pauvreté | Pauvreté ou exclusion sociale (2025) | 20,8 % | **15,0 %** |
| Bonheur | Satisfaction au travail, sur 10 (2023) | 7,1 | **7,9** |
| Bonheur | Sens de sa vie, sur 10 (2013, jamais remesuré) | 7,1 | **8,3** |

## Sans cible, faute de comparaison honnête

- **Santé :** écart d'années de vie entre riches et pauvres ; années avec une limitation forte.
- **Pouvoir d'achat :** pouvoir d'achat par ménage, niveau de vie médian réel et reste après dépenses contraintes, qui sont des séries françaises.
- **Espaces verts :** arbres autour des logements ; qualité des espaces verts dans les quartiers modestes.
- **Bonheur :** écart de satisfaction entre modestes et aisés.

Pour la suite de la chaîne (moteurs, stratégies, mesures) : [`OGSM.md`](OGSM.md). Pour tous les leviers étudiés : [`CLASSEMENT.md`](CLASSEMENT.md).

## Trois réserves

1. « Top 5 % » veut dire « parmi les pays mesurés », et leur nombre change d'une ligne à l'autre.
2. Être dans le top 5 % ne dit pas comment les autres pays y sont arrivés. Ces cibles ne prouvent l'efficacité d'aucune politique.
3. Aucune échéance n'est fixée.
