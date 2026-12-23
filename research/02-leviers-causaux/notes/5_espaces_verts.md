> **Archive de travail.** Cette note cite encore des sources retirées le 23 décembre 2026. Liste : `research/data/retraits.jsonl`. Ne pas citer cette note : utiliser `research/GOALS.md`, les rapports des études 2 et 3 et `research/data/`.

# Leviers causaux actionnables : proximité des citoyens aux espaces verts (France)

Notes compilées le 14 décembre 2026. Elles complètent `research_notes/Leviers et goals OGSM France/4_espaces_verts.md` et la section « Objectif 4 » du rapport, sans refaire ce qui y est déjà sourcé.

**Marques de source**
- **« lu »** : j'ai lu le texte primaire (PDF, page officielle, résumé de l'article dans PubMed/Europe PMC, ou données brutes) pendant cette session.
- **« résumé »** : chiffre repris d'un moteur de recherche, d'un communiqué ou d'une source secondaire, sans lecture du texte primaire.
- **« mémoire »** : connaissance antérieure, non revérifiée ici.
- **Vérification du 14 décembre 2026** : chaque lien a été ouvert. Les sources non « blue chip » (presse, mémoires d'étudiants, associations) et les affirmations qu'aucune source lue ne confirmait ont été supprimées. Toutes les sources restantes sont « lu ». Journal : `research_notes/_verification/02-leviers-causaux__5_espaces_verts.jsonl`.

**Niveaux de preuve (définis par l'utilisateur)**

| Niveau | Type d'étude |
|---|---|
| 1 | Méta-analyse ou revue systématique |
| 2 | Essai randomisé (ECR) |
| 3 | Quasi-expérience (différence de différences, expérience naturelle, avant/après avec témoin) |
| 4 | Modélisation (évaluation d'impact sanitaire) |
| 5 | Observationnel ou descriptif |

**Rappel de vocabulaire**
- **Moteur** (non actionnable) : par exemple, la part d'habitants à moins de 300 m d'un parc, ou la canopée.
- **Levier actionnable** : une règle, une ligne budgétaire, un dispositif de programme ou une cession foncière que l'acteur public fixe lui-même.

---

## 1. Les interventions de verdissement causent-elles des gains de santé, santé mentale, chaleur, sécurité, activité physique ?

### Takeaway

La preuve causale la plus solide vient d'un seul programme américain : le verdissement de terrains vagues à Philadelphie, évalué par essai randomisé en grappes (niveau 2).
- **Sécurité** : baisse modeste mais significative des violences par arme à feu et de la criminalité, plus forte dans les quartiers pauvres.
- **Santé mentale** : baisse du sentiment de dépression d'environ 40 %, avec des intervalles de confiance très larges.
- **Variable gênante** : sur les fusillades, le simple nettoyage-tonte a fait **au moins aussi bien** que le verdissement. L'ingrédient actif pourrait être l'entretien visible, pas le vert.

Sur l'activité physique, trois synthèses convergent (Hunter 2015 et 2019, task force américaine CPSTF 2021) : **l'aménagement seul a une preuve faible ou insuffisante** (Hunter 2019 : « largement inefficace »). Ce qui marche, c'est l'aménagement couplé à de l'animation ou de la promotion. La mortalité liée aux arbres n'a que des expériences naturelles américaines (niveau 3). Les chiffres européens de décès évités (superîlots de Barcelone ; canopée à 30 %, voir notes précédentes) sont des modélisations (niveau 4). Aucune évaluation causale française publiée n'a été trouvée, ni pour les cours Oasis, ni pour le Fonds vert.

### Cited Findings

**Essai randomisé de Philadelphie : criminalité (Branas et al., 2018, PNAS) — niveau 2, lu**

Dispositif de l'essai :
- 541 terrains vagues tirés au sort et regroupés en 110 grappes, réparties entre trois bras : verdissement, nettoyage seul, témoin.
- 18 mois avant et 18 mois après l'intervention (avril–mai 2013).
- Sources : données de police, 445 résidents enquêtés, ethnographie.
- Coût : environ **5 $/m² à la création, puis environ 0,50 $/m² par an d'entretien** — [PMC5866574](https://pmc.ncbi.nlm.nih.gov/articles/PMC5866574).

Effet du verdissement en intention de traiter (ville entière / quartiers sous le seuil de pauvreté) — [PMC5866574](https://pmc.ncbi.nlm.nih.gov/articles/PMC5866574) :

| Indicateur | Ville entière | Quartiers sous le seuil de pauvreté |
|---|---|---|
| Agressions par arme à feu | −2,7 % [−5,2 ; −0,2] | −9,1 % [−13,2 ; −5,0] |
| Cambriolages | −6,3 % [−8,3 ; −4,4] | −7,7 % [−10,6 ; −4,8] |
| Incivilités | −12,8 % [−21,4 ; −4,2] | −15,7 % [−27,2 ; −4,3] |

- **Le « −29 % » souvent cité** n'est pas l'effet principal. C'est l'estimation ajustée pour la contamination, bras « toute intervention » confondus, dans les quartiers pauvres : −29,1 % [−39,7 ; −18,5] — [PMC5866574](https://pmc.ncbi.nlm.nih.gov/articles/PMC5866574).
- **Perceptions des résidents** (bras verdissement, ville entière) : « ne sort pas par peur » −57,8 % [−82,0 ; −3,0] ; « passe du temps dehors à socialiser » +75,7 % [16,3 ; 163,2]. Ces deux effets ne sont pas significatifs dans les seuls quartiers pauvres. Aucun déplacement de la criminalité vers les zones voisines — [PMC5866574](https://pmc.ncbi.nlm.nih.gov/articles/PMC5866574).

**Même essai, fusillades avec blessés ou morts (Moyer et al., 2019, AJPH) — niveau 2, lu**
- Verdissement : **−6,8 %** [IC 95 % −10,6 ; −2,7].
- Simple tonte et ramassage des déchets : **−9,2 %** [IC 95 % −13,2 ; −4,8].
- Pas de déplacement vers les zones voisines. La tonte réduit même les fusillades dans l'anneau de 300 à 600 m (−13,6 %) — [PMC6301418](https://pmc.ncbi.nlm.nih.gov/articles/PMC6301418).

**Même essai, santé mentale (South et al., 2018, JAMA Network Open) — niveau 2, lu**
- 442 adultes recrutés, 342 analysés ; 37 grappes verdies, 36 nettoyées, 37 témoins.
- Sentiment de dépression : **−41,5 %** [−63,6 ; −5,9].
- Sentiment d'inutilité : −50,9 % [−74,7 ; −4,7].
- Détresse psychologique sévère (K6 ≥ 13) : −62,8 % [−86,2 ; +0,4], **non significatif**.
- Sous le seuil de pauvreté, dépression : −68,7 % [−86,5 ; −27,5].
- Coût indiqué : environ **1 597 $ par terrain + 180 $/an d'entretien** — [JAMA Netw Open](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2688343).
- Le bras « nettoyage seul » n'a eu aucun effet significatif sur la santé mentale — [JAMA Netw Open](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2688343).

**Youngstown, Ohio (Kondo et al., Urban Studies, 2016 ; en ligne 2015) — niveau 3, lu (résumé de l'article)**
- Différence de différences sur le programme « Lots of Green », comparé à des terrains témoins appariés.
- Baisses significatives des cambriolages autour des terrains stabilisés et des agressions autour des jardins communautaires, avec des baisses aussi dans les zones contiguës.
- Mais **hausse des vols de véhicules** autour des deux types de terrains — [Europe PMC, PMID 28529389](https://europepmc.org/article/MED/28529389).

**Activité physique : revue de Hunter et al. (2015, Soc Sci Med 124:246-256) — niveau 1, lu (résumé de l'article)**
- 12 études retenues sur 2 405.
- Aménagement seul : effet positif dans 4 études sur 9 (« some evidence »).
- Programmes d'activité physique combinés à un changement physique : positifs dans 3 études sur 3 (« more promising evidence ») — [IDEAS/RePEc](https://ideas.repec.org/a/eee/socmed/v124y2015icp246-256.html).

**Méta-synthèse narrative de Hunter et al. (2019, Environment International) — niveau 1, lu (résumé de l'article)** — [Europe PMC, PMID 31228780](https://europepmc.org/article/MED/31228780)
- 38 études retenues sur 6 997.
- Preuve « forte » pour :
  - les parcs (7/7) et les voies vertes (3/3) **en « double approche »** (aménagement + promotion), sur l'usage et l'activité physique ;
  - le verdissement de terrains vagues (4/4) sur la santé, le bien-être et les résultats sociaux ;
  - les arbres de rue (3/4) sur les résultats environnementaux.
- **Sans double approche, interventions « largement inefficaces »** : 7 études sur 12 sans effet.
- Équité : trop peu de preuves pour conclure.

**Revue de Derose et al. (2021, Preventive Medicine) — niveau 1, lu (résumé de l'article)**
- 27 études : 20 interventions sur le lieu, 7 interventions sur les personnes.
- La plupart des rénovations de parcs augmentent l'usage et l'activité physique au niveau du parc.
- Moins de la moitié des études sur le lieu sont de « haute » qualité — [Europe PMC, PMID 33745954](https://europepmc.org/article/MED/33745954).

**Task force américaine CPSTF (ratifiée en juillet 2021) — niveau 1, lu**
- Recommande les aménagements de parcs, sentiers et voies vertes **combinés** à au moins une autre intervention : implication des habitants, sensibilisation, programmes d'activité, amélioration de l'accès (dessertes, traversées, horaires élargis).
- Combinés : preuve suffisante d'une hausse du nombre de personnes pratiquant une activité modérée à vigoureuse sur place, médiane **+17,0 %** (7 études ; intervalle interquartile −3,3 à +29,1). Usage : médiane **+18,3 %** (9 études ; intervalle interquartile −2,4 à +130,6).
- **Aménagement seul : preuve insuffisante.** Résultats « incohérents » sur l'activité physique, hausse de l'usage — [CPSTF, Finding and Rationale Statement (CDC Stacks)](https://stacks.cdc.gov/view/cdc/168568/cdc_168568_DS1.pdf) ; [ODPHP](https://odphp.health.gov/healthypeople/tools-action/browse-evidence-based-resources/physical-activity-park-trail-and-greenway-infrastructure-interventions-when-combined-additional-interventions).

**Pocket parks de Los Angeles (Cohen et al., 2014, RAND, AJHP) — niveau 3 faible, lu (résumé de l'article)**
- Comparaison après intervention seulement, avec enquêtes de ménages avant et après autour de 3 pocket parks.
- Pour l'activité modérée à vigoureuse, les pocket parks se comparent favorablement aux aires de jeux des parcs voisins.
- **0,73 $ par heure-MET gagnée.**
- Les visiteurs marchaient en moyenne 0,25 mile (environ 400 m) — [Europe PMC, PMID 24380461](https://europepmc.org/article/MED/24380461).
- Rapport RAND (2016) : près de la moitié des habitants vivant à moins d'un mile d'un parc de Los Angeles ne l'utilisent pas — [RAND RR1573](https://www.rand.org/pubs/research_reports/RR1573.html) (lu).

**Mortalité et arbres : deux expériences naturelles américaines**
- **Agrile du frêne (Donovan et al., 2013, Am J Prev Med) — niveau 3, lu (résumé de l'article).** 15 États américains, 1990-2007. La perte d'arbres est associée à **15 080 décès cardiovasculaires et 6 113 décès respiratoires (voies basses) en plus**. Les auteurs présentent l'expérience naturelle comme une preuve de causalité plus forte que les études transversales antérieures — [Europe PMC, PMID 23332329](https://europepmc.org/article/MED/23332329).
- **Portland (Donovan et al., 2022, Environ Int) — niveau 3, lu (résumé de l'article).** Arbres plantés par Friends of Trees sur 30 ans.
  - Chaque arbre planté dans les 15 années précédentes : −0,21 [−0,30 ; −0,12] sur le taux de mortalité non accidentelle du secteur (décès pour 100 000 habitants).
  - Effet croissant avec l'âge de l'arbre : −0,154 [−0,323 ; +0,015] (non significatif) à 1-5 ans, −0,262 à 6-10 ans, −0,306 à 11-15 ans — [Europe PMC, PMID 36332494](https://europepmc.org/article/MED/36332494).

**Superîlots de Barcelone (Mueller et al., 2020) — niveau 4, lu (résumé de l'article)**
- Les 503 superîlots prévus éviteraient **667 décès prématurés par an** [235 ; 1 098] :
  - dioxyde d'azote : 291 ;
  - bruit : 163 ;
  - chaleur : 117 ;
  - **espaces verts : 60 [0 ; 119]**, à la limite de la significativité ;
  - activité physique : 36.
- C'est une projection, pas une mesure — [Europe PMC, PMID 31515043](https://europepmc.org/article/MED/31515043).
- Une étude de 2025 sur les trois premiers superîlots (Pérez et al., BMC Public Health) note le peu de preuves empiriques sur la santé — [PMC11831821](https://pmc.ncbi.nlm.nih.gov/articles/PMC11831821/) (lu).

**Cours Oasis à Paris : rafraîchissement**
- Le projet européen UIA OASIS (10 cours pilotes, novembre 2018 – octobre 2021 prévu) a prévu un protocole avant/après : deux stations fixes par site, l'une dans la cour, l'autre en zone de référence, plus des mesures mobiles et un indice de stress thermique.
- L'étude de cas UIA (mars 2021) a été écrite avant la phase d'évaluation ex post : elle **ne publie aucun résultat chiffré**. Grèves et Covid ont perturbé le projet et l'évaluation — [UIA, étude de cas OASIS](https://uia.urban-initiative.eu/en/pdf/1872) (lu).
- En avril 2023, l'Inspection générale de la Ville de Paris note que la partie thermique de l'évaluation (Météo France, LIED) n'est pas achevée. Elle juge le gain contre l'îlot de chaleur (nocturne) limité, mais réel le gain de fraîcheur de jour pour les usagers, surtout dans les cours très ensoleillées — [IG Paris, rapport 22-08](https://cdn.paris.fr/paris/2024/04/08/roc-22-08-etude-cours-oasis-avril-2023-efET.pdf) (lu).
- L'article de Karam, Hendel et al. (2023, actes de conférence Springer ; copie des auteurs sur arXiv) porte sur une seule cour (maternelle Maryse Hilsz), mesurée avant (2019) et après (2021) travaux. Il est méthodologique et **ne publie pas d'effet avant/après**. L'écart d'environ 2 °C qu'il cite est l'amplitude de variation, au cours de la journée, de l'écart d'indice UTCI à la station fixe — [arXiv 2408.07284](https://arxiv.org/abs/2408.07284) (lu).

**Cours d'école verdies aux Pays-Bas (van Dijk-Wesselius et al., 2018, Landscape and Urban Planning) — niveau 3, lu (via la revue systématique de Bikomeye et al., 2021)**
- 9 écoles (5 cours verdies, 4 témoins), environ 700 enfants de 7 à 11 ans, suivi sur 2 ans.
- Plus d'activité physique **chez les filles seulement**, surtout peu après le verdissement ; meilleure appréciation de la cour ; meilleure récupération attentionnelle après la récréation ; bénéfices partiels sur le bien-être social.
- **Pas d'effet sur le bien-être émotionnel** — [Europe PMC, PMC7827958](https://europepmc.org/article/PMC/PMC7827958).

**OMS Europe (2017), revue des interventions** — lu
- Les interventions « semblent les plus efficaces » quand l'amélioration physique est couplée à un volet d'engagement social ou de participation.
- Les groupes socio-économiques modestes en bénéficient particulièrement — [OMS Europe](https://www.who.int/europe/publications/m/item/urban-green-space-interventions-and-health--a-review-of-impacts-and-effectiveness.-full-report).

### Inferences
- **Levier « espace vert seul » vs « espace vert + programme ».** Les trois synthèses (Hunter 2015, Hunter 2019, CPSTF) disent la même chose : financer de l'aménagement sans animation, entretien ni promotion achète des m², pas de l'activité physique. C'est un argument pour lier toute ligne budgétaire d'aménagement à une ligne de fonctionnement.
- **À Philadelphie, le vert n'est pas forcément l'ingrédient actif.** Sur les fusillades, le nettoyage seul fait au moins aussi bien. Pour un décideur français, le levier causal démontré est « remettre en état et entretenir les délaissés », pas nécessairement « planter ».
- **Transférabilité faible.** Les terrains vagues de quartiers américains très pauvres n'ont pas d'équivalent direct en France. Les plus proches : friches, délaissés de voirie, pieds d'immeubles de bailleurs sociaux. Aucun essai européen comparable n'a été trouvé.
- **Le rafraîchissement des cours Oasis est revendiqué, pas démontré.** Le programme a démarré en 2018 ; 95 cours étaient aménagées fin 2022 (IG Paris). En avril 2023, l'évaluation thermique n'était pas achevée, et aucun chiffre avant/après publié n'a été trouvé.

### Gaps
- Aucune évaluation quasi-expérimentale française publiée sur la santé, la chaleur ou l'usage : ni cours Oasis, ni Fonds vert renaturation, ni nouveaux parcs (Clichy-Batignolles, Martin Luther King, parcs de la petite ceinture).
- Le texte intégral de Hunter 2015 n'a pas été lu (seulement le résumé de RePEc).
- Les résultats de l'évaluation de Barcelone « Climate Shelters in Schools » (ISGlobal) n'ont pas été cherchés, faute de budget.

---

## 2. Les instruments d'urbanisme (coefficient de biotope, protection des arbres, minimums d'espaces verts) changent-ils réellement la surface verte ou la canopée ?

### Takeaway
La preuve est mince, et il n'existe **aucune évaluation causale du coefficient de biotope**, ni à Berlin (où il existe depuis 1994), ni à Malmö, Seattle ou Londres. Il y a seulement des jugements qualitatifs (« efficace ») et des exemples de calcul. Pour la protection des arbres, il existe trois études de Floride :
- une avant/après à Tampa (niveau 3 faible) ;
- deux études transversales inter-villes (niveau 5) : +6,7 % de canopée avec une protection des arbres remarquables (43 villes), mais une ordonnance générale de préservation des arbres associée à **moins** de canopée (300 villes).

Le PLU bioclimatique de Paris (approuvé le 20 novembre 2024) est le cas français le plus ambitieux. Il n'a pas encore d'évaluation possible.

### Cited Findings

**Coefficient de biotope à Berlin (BFF)**
- Le Climate-ADAPT de l'Agence européenne de l'environnement juge l'outil « efficace » pour augmenter la couverture verte du centre de Berlin, puisque chaque projet neuf doit atteindre la cible. Les bénéfices « n'ont pas encore été quantifiés » — [Climate-ADAPT](https://climate-adapt.eea.europa.eu/en/metadata/case-studies/berlin-biotope-area-factor-2013-implementation-of-guidelines-helping-to-control-temperature-and-runoff/) (lu). C'est un jugement, pas une mesure.
- Exemple de calcul du Sénat de Berlin : une parcelle d'habitation de 750 m² passe de 0,04 à la cible de 0,45 (0,6 pour une construction neuve) — [berlin.de](https://www.berlin.de/sen/uvk/natur-und-gruen/landschaftsplanung/bff-biotopflaechenfaktor/berechnungsbeispiele/) (lu).
- Aucune évaluation de résultat n'a été trouvée.

**Facteurs de verdissement à Malmö, Seattle et Londres**
- Le rapport réalisé pour la Greater London Authority (2017) juge « positive » l'expérience des autres villes et affirme que ces dispositifs augmentent le verdissement dans les projets, sans présenter de mesure de résultat — [GLA](https://london.gov.uk/sites/default/files/osd38_urban_greening_factor_for_london_final_report.pdf) (lu).
- Aucun taux de conformité ni résultat d'audit après construction n'a été trouvé.

**Protection des arbres**
- **Landry & Pu (2010), Landscape and Urban Planning — niveau 3 faible, lu (résumé de l'article).** À Tampa, les parcelles bâties après les règles de protection de 1974 ont significativement plus de canopée que celles bâties avant, malgré une tendance à plus d'emprise bâtie. Les auteurs notent que d'autres facteurs jouent aussi — [USF](https://digitalcommons.usf.edu/geo_facpub/367).
- **Hilbert et al. (2019), Landscape and Urban Planning — niveau 5, lu (résumé de l'article).** Sur 43 municipalités de Floride, une protection des arbres remarquables est associée à **+6,7 % de canopée** (p = 0,048) — [USF](https://digitalcommons.usf.edu/geo_facpub/2161).
- **Salisbury et al. (2022), Frontiers in Forests and Global Change — niveau 5, lu.** Sur 300 villes de Floride, 2 ordonnances sur 8 prédisent significativement la canopée des zones bâties : la protection des arbres remarquables (+3,5 points, p = 0,03) et l'ordonnance de préservation des arbres, mais **en sens négatif** (−5,6 points, p = 0,02). Les autres prédicteurs sont les rafales des ouragans passés, l'occupation historique du sol et la densité de population — [Frontiers](https://www.frontiersin.org/articles/10.3389/ffgc.2022.742157).

**PLU bioclimatique de Paris (approuvé le 20 novembre 2024)** — lu — [Paris.fr](https://www.paris.fr/pages/plan-local-d-urbanisme-bioclimatique-vers-un-paris-plus-vert-et-plus-solidaire-23805)
- **Pleine terre** : sur les terrains de plus de 150 m², pleine terre et surfaces végétalisées « pouvant aller jusqu'à 65 % » de la parcelle.
- **Arbres protégés** : environ 100 000 arbres d'alignement et 266 arbres remarquables.
- **Espaces verts** : 327 ha « sanctuarisés », surtout en cœurs d'îlots ; 55 ha de nouveaux espaces verts, surtout dans 10 parcs.
- **Cibles** : 300 ha d'espaces verts ouverts au public d'ici 2040, 10 m² par habitant, 40 % du territoire désimperméabilisé d'ici 2050.
- Règlement écrit non lu ; seuils par zone inconnus.

**Autres repères français** — lu
- Le PLU(i)-HD de Bordeaux Métropole impose un pourcentage de pleine terre selon les zones (par exemple 15, 20, 35 %) et un coefficient de végétalisation d'au moins 5 % — [ADEME, expérimentations urbaines](https://experimentationsurbaines.ademe.fr/bas-carbone/wp-content/uploads/sites/2/2025/06/Bordeaux-Vegetalisation.pdf).
- Le coefficient de biotope peut être respecté en combinant d'autres surfaces éco-aménageables (parfois même verticales) tout en artificialisant les sols. L'OFB et le Cerema recommandent des pondérations d'au plus 0,5 pour les toitures végétalisées et 0,3 pour les façades, et privilégient le coefficient de pleine terre — [OFB-Cerema, 2025](https://ofb.gouv.fr/doc/le-coefficient-de-pleine-terre-un-outil-de-planification-au-service-de-la-transition-ecologique).

### Inferences
- **La règle d'urbanisme est le levier le plus utilisé et le moins évalué.** Elle ne touche que les parcelles qui se construisent, donc son effet est lent et proportionnel au rythme de construction. Elle agit surtout sur la verdure privée : elle sert la canopée et les indicateurs de l'article 8, pas la proximité d'un espace **public**.
- **Le coefficient de biotope peut être « joué ».** Une toiture végétalisée compte, mais elle n'apporte ni canopée ni accès. Le coefficient de pleine terre est plus robuste si l'objectif est la canopée.
- **Une règle de protection n'est pas forcément un levier de canopée.** En Floride, seule la protection des arbres remarquables va dans le bon sens ; l'ordonnance générale de préservation est associée à moins de canopée (association, pas causalité).
- **Évaluation possible.** Les données « Nature en ville » de l'IGN (deux millésimes, voir section 6) permettraient une différence de différences entre communes ayant adopté un coefficient de pleine terre ou de biotope et les autres. Cette étude n'existe pas.

### Gaps
- Aucune évaluation de résultat du coefficient de biotope de Berlin, du facteur de Malmö ou du facteur de verdissement de Londres.
- Aucune étude européenne sur l'effet des règles de protection des arbres.
- Règlement écrit du PLU bioclimatique de Paris non lu.

---

## 3. Ouvrir des espaces verts fermés (cours d'école, accords d'usage partagé) : quelle preuve ?

### Takeaway
Il existe une quasi-expérience américaine (Farley 2007, La Nouvelle-Orléans, niveau 3). Ouvrir une cour d'école **avec des surveillants** a donné 84 % d'enfants actifs dehors de plus que dans le quartier témoin, cour comprise (+30 % hors de la cour). Mais **la surveillance faisait partie de l'intervention**. À Paris, l'ouverture de 42 cours d'école le samedi est documentée comme dispositif, avec gardiennage et nettoyage assurés par la Ville. Seule une douzaine sont des cours Oasis, et aucune évaluation de fréquentation ou d'effet n'a été trouvée. La preuve repose sur une seule étude pilote.

### Cited Findings

**Farley et al. (2007), AJPH — niveau 3, lu** — [PMC1963283](https://pmc.ncbi.nlm.nih.gov/articles/PMC1963283)
- Deux quartiers appariés de La Nouvelle-Orléans. Dans l'un, la cour d'école est ouverte après l'école et le samedi, **avec des surveillants rémunérés** (surtout des enseignants) qui n'organisaient pas d'activités.
- Usage : 71,4 enfants en moyenne en semaine et 25,8 le week-end pendant l'année scolaire ; 66 % d'entre eux actifs.
- Enfants dehors et actifs : **+84 % par rapport au quartier témoin**, quartier et cour réunis ; +30 % sans compter la cour.
- Baisse relative du temps d'écran déclaré, visible seulement la deuxième année et due en partie à une hausse dans l'école témoin.

**Accords d'usage partagé (Lafleur et al., 2013, Preventing Chronic Disease) — niveau 5, lu**
- Dans 12 sites scolaires à usage partagé du comté de Los Angeles, l'usage par les habitants était **16 fois plus élevé** pendant les programmes d'activité physique qu'en l'absence de programme — [PMC3675908](https://pmc.ncbi.nlm.nih.gov/articles/PMC3675908/).

**Paris : ouverture des cours au public**
- Le projet OASIS revendique d'avoir fait des cours des « espaces communs » ouverts aux habitants. Les assemblées citoyennes ont été abandonnées (grèves, Covid) — [UIA, étude de cas OASIS](https://uia.urban-initiative.eu/en/pdf/1872) (lu).
- L'ouverture des cours le samedi, testée dans onze écoles et un collège, a été étendue à une quarantaine de sites en mai 2021. Aux beaux jours, 42 cours ouvrent le samedi de 10 h à 19 h ; en hiver, une quinzaine jusqu'à 17 h. Seule une douzaine sont des cours Oasis. La Ville prévoit un gardiennage dans chaque cour et un nettoyage après les activités, assurées par des associations — [IG Paris, rapport 22-08](https://cdn.paris.fr/paris/2024/04/08/roc-22-08-etude-cours-oasis-avril-2023-efET.pdf) (lu).
- Aucune donnée de fréquentation n'a été trouvée.

**Taille des cours**
- Les cours citées font de 359 m² à 1 600 m² (0,04 à 0,16 ha) : bien moins que le seuil OMS de 0,5 ha — [IG Paris](https://cdn.paris.fr/paris/2024/04/08/roc-22-08-etude-cours-oasis-avril-2023-efET.pdf) ; [ADEME, Montrouge](https://agirpourlatransition.ademe.fr/collectivites/aides-financieres/catalogue-rex/ilot-fraicheur). L'INSEE retient les parcs et jardins à partir de 0,1 ha — [Insee Première 2049](https://www.insee.fr/fr/statistiques/8558420).

### Inferences
- **Le levier causal est « ouvrir et surveiller », pas « ouvrir ».** Le coût récurrent est un coût de personnel (gardiennage, nettoyage), pas d'investissement. Paris le fait déjà pour ses cours ouvertes le samedi. Une ouverture sans gardien n'a pas été testée dans les sources trouvées.
- **Mesurer l'effet sur la proximité.** L'INSEE pourrait compter les cours ouvertes comme espaces publics à horaires restreints. Ce choix de définition fait mécaniquement monter le moteur « part à moins de 300 m » sans changement d'usage réel.

### Gaps
- Aucune évaluation française (Paris, Lille, Lyon) de la fréquentation ou de l'effet sur l'activité physique des cours ouvertes le week-end.
- Aucune évaluation des ouvertures de jardins de bailleurs sociaux, d'hôpitaux ou de cimetières.

---

## 4. Gentrification verte : preuve causale, en France et en Europe

### Takeaway
L'effet de hausse des prix est bien établi par la méthode des prix hédoniques. La méta-analyse de Bockarjova 2020 est déjà dans les notes précédentes. Mais **aucune étude européenne évaluée par des pairs n'a été trouvée qui mesure par différence de différences les loyers ou les départs de ménages après la création d'un parc**. Les seuls travaux quasi-expérimentaux européens trouvés étaient des mémoires d'étudiants, écartés car non évalués par des pairs.

En France, il y a deux sources :
- Bureau et Glachant (2010) : les politiques parisiennes « Quartiers verts » et « Quartiers tranquilles » ont fait monter les prix de 3 % et 1,5 %. Mais ces politiques réaménagent les rues en faveur des modes non motorisés ; ce ne sont pas des créations de parcs ;
- Anguelovski, qui cite Nantes comme ville où le verdissement est le « moteur principal » de la gentrification.

Aucune des deux ne mesure de départs de ménages.

### Cited Findings

**Paris, Bureau et Glachant (2010, Économie et Prévision ; auteurs de Mines Paris) — niveau 5, lu (résumé de l'article)**
- Méthode des prix hédoniques. Les politiques « Quartiers verts » et « Quartiers tranquilles », qui réorganisent des quartiers (18 % de la surface de Paris) pour favoriser les modes de déplacement non motorisés, ont fait monter la valeur des logements de **3 %** et **1,5 %** — [RePEc](https://ideas.repec.org/a/cai/ecoldc/ecop_192_0027.html).

**Nantes** — lu
- Selon Anguelovski, interviewée dans *La Santé en action* (Santé publique France, n° 467, 2024), le verdissement est le « moteur principal » de la gentrification dans certaines villes, comme Nantes, Seattle, Atlanta ou Vancouver ; à Barcelone, développement immobilier et verdissement ont joué ensemble — [Santé publique France](https://www.santepubliquefrance.fr/docs/article/les-classes-populaires-beneficient-moins-des-bienfaits-de-la-vegetalisation-des-villes-interview).
- Cela correspond à l'étude Anguelovski 2022 (Nature Communications, 28 villes), modèle bayésien d'association, déjà dans les notes : Nantes y est une ville « leader » où le verdissement seul explique la gentrification — [PMC9250502](https://pmc.ncbi.nlm.nih.gov/articles/PMC9250502).

**Hors Europe**
- **Nankin (Yu et al., 2024, Land) — niveau 3, lu.** Différence de différences à plusieurs périodes : les logements à moins de 800 m d'un nouveau parc prennent de la valeur. La prime est maximale pour les parcs de taille moyenne (2 199 RMB/m², contre 1 340 pour les grands parcs ; non significative pour les petits) — [MDPI Land](https://mdpi.com/2073-445X/13/10/1663).

**Contrepoint**
- Anguelovski et al. (2024, Urban Forestry & Urban Greening), 26 villes : le verdissement attire de plus en plus le développement immobilier. Mais à Amsterdam, l'héritage de droits et de politiques du logement protège contre les inégalités ; les effets « ne sont pas toujours nuisibles » à l'équité sociale — [UAB](https://ddd.uab.cat/pub/artpub/2024/300364/urbforurb_a2024m11v101p128376.pdf) (lu ; déjà dans les notes).

### Inferences
- **Hausse des prix démontrée, éviction non.** Une hausse des prix est presque certaine autour d'un nouveau parc attractif. L'éviction des ménages modestes n'est pas démontrée en France.
- **Le parc social limite le risque.** En QPV, la part élevée de logements sociaux à loyer encadré devrait amortir l'effet. Le risque se reporte sur le parc privé en bordure de QPV. [Inférence, cohérente avec le cas d'Amsterdam (Anguelovski 2024) ; non testée en France.]
- **Qui dit quoi :**
  - Anguelovski et le BCNUEJ (Barcelona Lab for Urban Environmental Justice and Sustainability, UAB) : la gentrification verte est réelle et fréquente dans les villes moyennes ; la même équipe montre qu'une politique du logement forte (Amsterdam) en limite les effets.
  - Bureau et Glachant 2010 : hausse des prix mesurée à Paris, sans mesure des départs, et pour des aménagements de rues plutôt que des parcs.

### Gaps
- Aucune étude française par différence de différences sur loyers ou départs de ménages : Clichy-Batignolles, Rives de Saône, quais de Bordeaux, petite ceinture.
- Les données DVF (valeurs foncières) et Filosofi permettraient cette étude ; elle n'a pas été trouvée.

---

## 5. Coûts par levier (investissement et entretien)

### Takeaway
Les coûts français sont épars et non normalisés :
- **cour Oasis (Paris)** : 300 à 600 €/m², moyenne 450 €/m² ;
- **arbre complet** (fosse, plantation, arrosage) : 300 à 3 500 € ;
- **entretien d'un arbre** : 30 à 100 € par an.

Aucun coût par habitant nouvellement à moins de 300 m n'existe, ce qui est la métrique dont un objectif « proximité » aurait besoin. Le seul coût-efficacité causal trouvé est américain : 0,73 $ par heure-MET pour les pocket parks, et environ 5 $/m² + 0,50 $/m² par an pour le verdissement de terrains vagues.

### Cited Findings

**Cours Oasis** — [IG Paris, rapport 22-08 (avril 2023)](https://cdn.paris.fr/paris/2024/04/08/roc-22-08-etude-cours-oasis-avril-2023-efET.pdf) (lu)
- **Paris** : selon la direction des constructions publiques (DCPA), une cour Oasis coûte de 300 à 600 €/m², soit 450 €/m² en moyenne. Sur 20 cours aménagées depuis 2020, l'Inspection générale trouve 400 €/m² toutes dépenses confondues ; une seule est sous 300 €/m² et sept dépassent 600 €/m². Exemple : la maternelle Emeriau, un peu plus de 400 k€, soit près de 700 €/m².
- **Montrouge** : 1 600 m² pour 1 M€, soit environ 625 €/m² (calcul) — [ADEME, retours d'expérience](https://agirpourlatransition.ademe.fr/collectivites/aides-financieres/catalogue-rex/ilot-fraicheur) (lu).
- **Entretien** : jugé « un coût significatif » par l'Inspection générale. Exemple cité : une régie de quartier chiffre à 5 850 € la prestation d'entretien des végétaux d'une cour de collège, avec deux interventions par mois (période non précisée).

**Arbres** — [DREAL PACA, fiches coût global](https://www.dre.provence-alpes-cote-d-azur.developpement-durable.gouv.fr/IMG/pdf/cout_global_07_fiches_techniques_vegetation.pdf) (lu)
- Arbre complet (fosse, plantation, arrosage) : 300 à 3 500 € selon la taille et l'essence.
- Entretien : 30 à 100 € par an.
- Pour comparaison, arbuste : 50 à 300 € la plantation, 20 à 50 € par an.

**Gazon** (investissement) : 10 à 30 €/m² — [DREAL PACA](https://www.dre.provence-alpes-cote-d-azur.developpement-durable.gouv.fr/IMG/pdf/cout_global_07_fiches_techniques_vegetation.pdf) (lu).

**Philadelphie**
- Environ 5 $/m² à la création, puis environ 0,50 $/m² par an — [PMC5866574](https://pmc.ncbi.nlm.nih.gov/articles/PMC5866574) (lu).
- 1 597 $ par terrain, puis 180 $ par an — [JAMA Netw Open](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2688343) (lu).

**Pocket parks de Los Angeles** : 0,73 $ par heure-MET gagnée — [Europe PMC](https://europepmc.org/article/MED/24380461) (lu, résumé de l'article).

**Portland, coûts-bénéfices** : Donovan 2022 valorise la mortalité évitée avec la valeur statistique de la vie de l'Agence américaine de protection de l'environnement (EPA). Planter un arbre dans chacun des 140 secteurs de recensement de Portland rapporterait 14,2 M$ par an [8,0 ; 20,4], pour un coût d'entretien annuel de 2 716 à 13 720 $ — [Europe PMC](https://europepmc.org/article/MED/36332494) (lu, résumé de l'article).

### Inferences
- **Ordre de grandeur.** Une cour Oasis comme Emeriau (un peu plus de 400 k€) coûte autant que 115 à 1 300 arbres complets, selon le coût unitaire. Le choix entre les deux leviers dépend du moteur visé : proximité d'un lieu d'usage, ou canopée et chaleur.
- **Le coût d'entretien est sous-documenté partout.** C'est pourtant ce coût qui porte l'effet causal démontré à Philadelphie.

### Gaps
- Aucun coût par habitant nouvellement desservi (à moins de 300 m) pour aucun levier, en France ou ailleurs.
- Aucun barème public en €/m² trouvé pour la désimperméabilisation ou l'entretien.
- Coût d'ouverture et de gardiennage des cours le week-end non trouvé.

---

## 6. Lacunes à combler : OMS, article 8, QPV, ODD 11.7.1, canopée nationale

### Takeaway
- **OMS.** Le seuil « 0,5 à 1 ha à moins de 300 m » est explicitement une **« règle empirique »** (*rule of thumb*). Le rapport OMS 2016 dit qu'il n'existe « aucune recommandation universellement acceptée » sur la distance. Le seuil est repris d'un indicateur européen de 2003, pas d'une courbe dose-réponse.
- **Article 8 du règlement européen.** Année de référence **2024**. Exclusion possible des zones où les espaces verts urbains dépassent 45 % **et** la canopée dépasse 10 % (les deux conditions).
- **QPV.** Les QPV ne sont **pas** en retard : l'INSEE régional montre qu'ils ont un **meilleur** accès de proximité (Grand Est : 70 % contre 55,6 %). Cela contredit la prémisse du troisième Goal proposé dans le rapport.
- **ODD 11.7.1.** Pas de valeur nationale. ONU-Habitat publie des estimations 2020 pour 21 villes françaises : médiane 73 % d'accès à moins de 400 m, Paris 51,6 %.
- **Canopée nationale.** Une base nationale existe désormais (IGN, « Indicateurs nationaux nature en ville », 4 285 communes, deux millésimes). Mon calcul donne une canopée de **38,3 % de la surface communale cumulée** (2021-2023) contre 36,8 % (2017-2020). Ce chiffre porte sur des communes entières, forêts comprises.

### Cited Findings

**OMS 2017, « Urban green spaces: a brief for action »** (PDF p. 11) — lu — [IRIS OMS](https://iris.who.int/server/api/core/bitstreams/ac6c76f4-7840-404f-8b8b-1ce3de666bc1/content) ; [page OMS](https://www.who.int/europe/publications/i/item/9789289052498)
- Rubrique « Put the green space close to people », recommandation exacte : « As a rule of thumb, urban residents should be able to access public green spaces of at least 0.5–1 hectare within 300 metres' linear distance (around 5 minutes' walk) of their homes. »
- Même rubrique : « Use greening opportunities in other sectors and projects (greening of schools, business areas, shopping areas, housing estates and similar) and promote private green areas. »

**OMS 2016, « Urban green spaces and health »** — lu — [IRIS OMS](https://iris.who.int/server/api/core/bitstreams/74006ead-650d-4fca-815a-f1ff53c1eea1/content) ; [page OMS](https://www.who.int/europe/publications/i/item/WHO-EURO-2016-3352-43111-60341)
- **Pas de seuil universel** (PDF p. 35) : « there is no universally accepted guidance on a distance threshold that defines 'accessible' ».
- **Origine du seuil** : l'indicateur commun européen est « the percentage of citizens living within 300 m from a public open area of minimum size 0.5 hectares (Ambiente Italia Research Institute, 2003) ». Ce même indicateur assimile 300 m à environ 15 minutes de marche, alors que Natural England y voit 5 minutes. Natural England, lui, retient **au moins 2 ha** à 300 m.
- **Indicateur suggéré** (PDF p. 41) : espaces verts urbains de l'Urban Atlas, classe 1.4.1, avec « two minimum sizes of 0.5 ha (core indicator) or 1.0 ha (additional indicator) », et « A linear distance of 300 m is reasonable as it corresponds to approximately 5 min walking distance ».
- **Verdure contre distance** (PDF p. 19, à propos de Triguero-Mas 2015) : « The associations were stronger for surrounding greenness (measured by NDVI) than for distance to green space. »

**Règlement (UE) 2024/1991, article 8** — lu — [EUR-Lex](https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=OJ:L_202401991) ; [Wallonie, note article 8](https://biodiversite.wallonie.be/files/02.DOCUMENTS/03.Agir/restauration_nature/Note%20%c3%a0%20destination%20des%20experts%20et%20parties%20prenantes%20-%20RRN%20ART8.pdf)
- **§ 1** : « D'ici au 31 décembre 2030, les États membres veillent à ce qu'il n'y ait pas de perte nette de la surface totale nationale des espaces verts urbains ni du couvert arboré urbain des zones d'écosystème urbain, déterminées conformément à l'article 14, paragraphe 4, **par rapport à 2024**. Aux fins du présent paragraphe, les États membres peuvent exclure de ces surfaces totales nationales les zones d'écosystème urbain dans lesquelles la part des espaces verts urbains dans les centres urbains et les pôles urbains **dépasse 45 % et** la part du couvert arboré urbain **dépasse 10 %**. »
- **§ 2** : « À compter du 1er janvier 2031, les États membres obtiennent une tendance à l'augmentation de la surface totale nationale des espaces verts urbains, y compris au moyen de l'intégration d'espaces verts urbains dans les bâtiments et infrastructures, […] mesurée tous les six ans à compter du 1er janvier 2031, jusqu'à ce qu'un niveau satisfaisant, fixé conformément à l'article 14, paragraphe 5, soit atteint. »
- **§ 3** : tendance à l'augmentation du couvert arboré urbain **dans chaque zone d'écosystème urbain**, mesurée tous les six ans à compter du 1er janvier 2031.
- **Définitions** (art. 3, points 20 et 21) : données du service Copernicus de surveillance des terres ; la canopée utilise la couche Tree Cover Density. Selon la note wallonne, la résolution de cette couche ne permet pas de prendre en compte la plupart des arbres isolés.
- **Correction des notes précédentes.** Ma recollection de « >45 % / >10 % » était juste, mais les deux conditions sont **cumulatives** (« et »). L'année de référence est 2024, pas « l'entrée en vigueur ».

**QPV et revenus (INSEE, régional)**
- **Grand Est** (Insee Analyses n° 221, 15 septembre 2026 ; Filosofi 2019, OpenStreetMap, BD TOPO ; 8 grands centres, 1,4 M d'habitants) — lu — [INSEE](https://www.insee.fr/fr/statistiques/9042031)
  - À moins de 5 minutes à pied (300 m d'un parc d'au moins 0,1 ha ou d'une forêt publique d'au moins 0,5 ha) : **environ 70 % des habitants de QPV, contre 55,6 %** pour l'ensemble des centres.
  - À moins de 15 minutes : **84 % contre 76,1 %**.
  - Exceptions : Metz est le seul centre où les QPV sont moins bien lotis ; à Troyes, moins de 4 habitants de QPV sur 10 sont à moins de 5 minutes.
  - Aucune ventilation par revenu.
- **Pays de la Loire** (Insee Analyses n° 148-150, décembre 2025) — lu
  - Angers : « les habitants des quartiers prioritaires […] disposent, globalement, plus souvent d'espaces verts publics à proximité » — [INSEE 8675109](https://www.insee.fr/fr/statistiques/8675109).
  - Le Mans : 8 habitants de QPV sur 10 à moins de 5 minutes d'un parc ou jardin ; 62 % des ménages pauvres contre 54 % de l'ensemble — [INSEE 8675105](https://www.insee.fr/fr/statistiques/8675105).
  - Nantes : à moins de 5 minutes, 52 % des ménages pauvres contre 48 % de l'ensemble ; 53 % des habitants de QPV, 6 points au-dessus de la moyenne. Mais l'accès dans les QPV nantais reste inférieur à celui des QPV du référentiel — [INSEE 8673865](https://www.insee.fr/fr/statistiques/8673865).
- **Niveau national** : aucune ventilation QPV ou revenu trouvée. L'Insee Première 2049 n'en donne pas — [INSEE](https://www.insee.fr/fr/statistiques/8558420) (lu). Rien de l'Observatoire national de la politique de la ville n'a été trouvé.

**ODD 11.7.1 (base mondiale ONU, API interrogée le 14 décembre 2026)** — lu — [UN SDG API, EN_ACS_URB_OPENSP](https://unstats.un.org/sdgapi/v1/sdg/Series/Data?seriesCode=EN_ACS_URB_OPENSP&areaCode=250) ; [EN_URB_OPENSP](https://unstats.un.org/sdgapi/v1/sdg/Series/Data?seriesCode=EN_URB_OPENSP&areaCode=250)
- **Statut** : aucune valeur nationale française. 21 villes, année 2020, nature « E » (valeur estimée, issue de l'Urban Indicators Database d'ONU-Habitat, et non rapportage national).
- **Accès à un espace public ouvert à moins de 400 m** (EN_ACS_URB_OPENSP) : médiane **73,2 %**, moyenne 69,5 %.
  - Plus bas : Nîmes 34,4 %, Metz 39,0 %, Marseille 46,5 %, Toulouse 47,2 %, **Paris 51,6 %**.
  - Plus haut : Douai 94,6 %, Dijon 93,5 %, Besançon 91,1 %.
  - Lyon 66,5 %.
- **Part de la surface bâtie en espace public ouvert** (EN_URB_OPENSP) : médiane 17,0 %, de 13,0 % (Besançon) à 23,2 % (Grenoble) ; Paris 16,1 %. Valeurs 2020, sauf Douai (2025).

**Canopée et espaces verts urbains : base nationale IGN « Indicateurs nationaux nature en ville »** — lu
- **Source** : IGN, mise à jour le 26 novembre 2026, Licence Ouverte. Couvre 4 285 communes denses et intermédiaires (métropole et DROM). Deux millésimes : M1 2017-2020, M2 2021-2023 — [data.gouv.fr](https://www.data.gouv.fr/datasets/indicateurs-nationaux-nature-en-ville) ; données tirées du flux WFS `communes_nature_en_ville` sur data.geopf.fr.
- **Mon calcul** (sommes des surfaces sur les 4 285 communes ; recalculé lors de la vérification) :

| Indicateur | M1 (2017-2020) | M2 (2021-2023) |
|---|---|---|
| Couvert arboré, en % de la surface communale cumulée (7,35 M ha) | 36,8 % | **38,3 %** |
| Espaces verts urbains | 64,5 % | 65,0 % |

  - Canopée médiane par commune en M2 : 25,8 %.
  - 9,9 % des communes sont sous 10 % de canopée ; 41,2 % sont à 30 % ou plus.
  - **26,8 % des communes perdent de la canopée** entre M1 et M2.
- **Grandes villes, canopée M2** (année de prise de vue) :

| Ville | Canopée M2 | Rappel M1 |
|---|---|---|
| Strasbourg (2021) | 28,6 % | — |
| Marseille (2023) | 23,3 % | 19,5 % |
| Nantes (2022) | 22,7 % | — |
| **Paris (2021)** | **22,1 %** | 21,3 % |
| Toulouse (2022) | 21,1 % | — |
| **Lyon (2023)** | **19,9 %** | 19,2 % |
| Saint-Denis (2021) | 16,2 % | — |
| Lille (2021) | 16,1 % | — |
| Bordeaux (2021) | 13,6 % | — |

- **Écart avec le chiffre de la Ville de Paris** : Paris annonce un indice de canopée de 23,58 %, actualisé avec des images satellite de 2023 (méthode différente) — [Paris.fr](https://www.paris.fr/pages/la-saison-des-plantations-2024-2025-est-lancee-120-nouvelles-rues-et-places-vegetalisees-29620) (lu). Le plan Canopée de Lyon donne une surface ombragée par les arbres « actuellement de 27 % en moyenne », mais à l'échelle de la Métropole — [Grand Lyon, Plan Canopée](https://developpementdurable.grandlyon.com/en-actions/dispositifs-partenariaux/plan-canopee-larbre-au-service-du-climat-urbain/) (lu (navigateur)).

### Inferences
- **Le seuil OMS est une convention, pas une preuve.** Il vient d'un indicateur européen de 2003 sans cible, repris comme « règle empirique ». Le même rapport OMS dit que la verdure environnante prédit mieux la santé que la distance. Cela renforce la conclusion des notes précédentes : la santé suit la verdure, pas la distance au parc.
- **Le troisième Goal du rapport repose sur une prémisse fausse.** Il est formulé comme « Les quartiers modestes rattrapent les autres en accès aux espaces verts » et suppose une inégalité « mesurée nulle part ». Or, là où l'INSEE l'a mesurée (Grand Est, Pays de la Loire), les QPV ont un **meilleur** accès de proximité que la moyenne locale. L'inégalité porte probablement sur la **qualité**, la taille, la sécurité et l'usage (pelouses résiduelles de grands ensembles), pas sur la distance. C'est cohérent avec l'hypothèse « gênante » des notes précédentes. Un objectif d'équité fondé sur la distance serait déjà atteint en QPV et ne mesurerait rien d'utile.
- **Le chiffre national de canopée n'est pas un « taux de canopée urbaine ».** Les 38 % incluent forêts et zones agricoles des communes denses et intermédiaires. Pour l'article 8, il faut la « zone d'écosystème urbain », plus restreinte, que je n'ai pas. Un chiffre pondéré par la population ou limité au tissu bâti serait bien plus bas. Les villes-centres sont autour de 14 à 29 %.
- **La hausse de +1,5 point entre M1 et M2 est à prendre avec prudence.** Les prises de vue n'ont pas les mêmes années selon les départements, et la méthode a pu changer. Que plus d'un quart des communes perdent de la canopée est en revanche un signal utile pour l'objectif « pas de perte nette » de l'article 8.
- **Les sources d'accès se contredisent.** L'ODD 11.7.1 (400 m à pied, tout espace public ouvert, ONU-Habitat) met Paris à 51,6 %, alors que l'INSEE (300 m, parcs et jardins d'au moins 0,1 ha et forêts publiques) le met à 60,1 % — [Insee Première 2049](https://www.insee.fr/fr/statistiques/8558420). Les définitions diffèrent trop pour comparer, ce qui illustre la dispute d'indicateurs déjà notée.

### Gaps
- Pas de ventilation nationale QPV ou revenu ; seulement deux régions publiées (Grand Est, Pays de la Loire). Les autres Insee Analyses régionaux de la même série n'ont pas été recherchés un par un.
- Pas de canopée nationale restreinte aux zones d'écosystème urbain de l'article 8. L'outil « Nature en ville » de la DGALN le calculera ; aucun chiffre publié n'a été trouvé.
- Pas de canopée pondérée par la population.
- Aucune valeur nationale de l'ODD 11.7.1 publiée par l'INSEE ou le SDES n'a été trouvée.

---

## Synthèse : leviers actionnables et preuve causale

| Levier actionnable (qui le fixe) | Moteur ou résultat visé | Meilleure preuve causale | Niveau | Effet | Coût connu | Contesté par, limites |
|---|---|---|---|---|---|---|
| Remise en état et verdissement des délaissés, avec entretien (budget municipal) | Sécurité, santé mentale, usage de l'espace dehors | Branas 2018 ; South 2018 ; Moyer 2019 (même essai) | 2 | Armes à feu −2,7 % (ville) à −9,1 % (quartiers pauvres) ; dépression −41,5 % | Environ 5 $/m² + 0,50 $/m² par an | **Le nettoyage seul fait aussi bien sur les fusillades** (Moyer). Contexte américain. Intervalles larges sur la santé mentale |
| Aménagement de parc **couplé** à de la programmation ou de la promotion (budget d'investissement + fonctionnement) | Usage, activité physique | Hunter 2019 ; CPSTF 2021 ; Derose 2021 | 1 | Usage +18,3 % et activité modérée à vigoureuse +17,0 % en médiane (CPSTF) | — | Aménagement seul inefficace dans 7 études sur 12 (Hunter 2019) ; preuve insuffisante (CPSTF) |
| Pocket parks en quartiers modestes (programme municipal) | Activité physique | Cohen 2014 | 3 faible | 0,73 $ par heure-MET | — | Pas de vrai groupe témoin ; la moitié des riverains n'utilisent pas les parcs (RAND) |
| Ouverture des cours d'école **avec surveillance** (convention école-ville) | Proximité, activité physique des enfants | Farley 2007 | 3 | +84 % d'enfants actifs dehors (cour comprise ; +30 % hors cour) | Coût de personnel, non chiffré | Une seule étude pilote ; aucune évaluation parisienne |
| Végétalisation des cours (Oasis) | Chaleur, bien-être des enfants | van Dijk-Wesselius 2018 ; UIA OASIS (pas de résultat chiffré) | 3 | Activité physique des filles en hausse ; bien-être émotionnel inchangé | 300 à 600 €/m² (Paris) | Rafraîchissement non démontré dans les publications trouvées ; évaluation thermique inachevée en 2023 |
| Plantation d'arbres de rue (budget, plans canopée) | Canopée, mortalité | Donovan 2022 (Portland) ; Donovan 2013 (perte d'arbres) | 3 | −0,21 décès pour 100 000 par arbre planté, effet croissant avec l'âge | 300 à 3 500 € par arbre, puis 30 à 100 € par an | Expériences naturelles américaines ; aucune donnée européenne |
| Protection des arbres remarquables dans le PLU | Canopée | Landry & Pu 2010 ; Hilbert 2019 ; Salisbury 2022 | 3 faible / 5 | +6,7 % de canopée (association) | Quasi nul pour la collectivité | Floride seulement ; facteurs confondants ; ordonnance générale de préservation associée à moins de canopée |
| Coefficient de biotope ou de pleine terre dans le PLU | Canopée, espaces verts urbains (article 8) | Aucune | — | Non mesuré | Supporté par le constructeur | Jugement « efficace » sans données (Climate-ADAPT) |
| Superîlots, piétonnisation avec verdissement | Mortalité (air, bruit, chaleur, vert) | Mueller 2020 | 4 | 667 décès évités par an, dont 60 pour le vert [0 ; 119] | — | Projection ; peu de preuve empirique (étude 2025) |

### Inferences globales
- **Seuls deux leviers ont une preuve causale robuste :** remettre en état et entretenir l'espace délaissé, et coupler aménagement et programmation. Aucun des deux n'est un levier de « proximité » au sens INSEE.
- **Aucun levier n'a de preuve causale sur le moteur INSEE.** Les leviers qui font bouger ce moteur (« % à moins de 300 m » : ouverture de cours, petits parcs, création de parcs) n'ont aucune étude causale de l'effet sur ce moteur. L'effet est mécanique : un espace ouvert près de chez soi compte. La preuve manque sur la santé qui en découle.
- **L'article 8 et les règles de PLU poussent la verdure privée et la canopée,** qui ont la meilleure association avec la santé, mais aucune preuve causale française.
