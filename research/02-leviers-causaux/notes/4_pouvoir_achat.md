> **Archive de travail.** Cette note cite encore des sources retirées le 23 décembre 2026. Liste : `research/data/retraits.jsonl`. Ne pas citer cette note : utiliser `research/GOALS.md`, les rapports des études 2 et 3 et `research/data/`.

# Pouvoir d'achat (France, en local et en relatif) : leviers actionnables dont l'effet causal est établi

Notes rédigées le 14/12/2026. Elles complètent [3_pouvoir_achat.md](../Leviers%20et%20goals%20OGSM%20France/3_pouvoir_achat.md) et [6_complements_demande_smic_hly.md](../Leviers%20et%20goals%20OGSM%20France/6_complements_demande_smic_hly.md) sans refaire ce qui y est déjà sourcé. Les instruments d'emploi (SMIC, allègements, retraites, emploi des seniors) sont hors périmètre ici.

**Conventions**
- **Statut de lecture.** « lu » = lu dans la source (PDF, page ou API). Après la vérification du 14/12/2026, toutes les affirmations restantes sont « lu » ; quand une autre version a été lue, elle est indiquée entre parenthèses. Les affirmations reposant seulement sur une source non blue chip, ou sur une source illisible, ont été supprimées.
- **Niveau de preuve causale.** (1) méta-analyse ; (2) essai randomisé ; (3) quasi-expérience (différence de différences, discontinuité, contrôle synthétique, expérience naturelle) ; (4) simulation ou modélisation (microsimulation, modèle structurel, modèle macro, élasticités OCDE) ; (5) observationnel ou descriptif.
- **Vocabulaire.** Un « moteur » est un résultat intermédiaire (prix, loyers, productivité, salaires). Un « levier » est l'instrument que l'acteur public règle lui-même.

**Accès aux sources pendant la session**
- Inaccessibles : les sites du Trésor et le serveur des conférences NBER (aucune réponse), les pages web de l'OCDE (403), la page DEPP sur PIAAC (403), la note IPP n°125 (404). HAL et les brèves de vie-publique.fr sont protégés par un contrôle anti-robot, non contourné.
- Contournements : l'Étude OCDE a été lue dans sa version PDF française. Le rapport Chapelle-Fack a été lu dans sa version complète, hébergée par la CLCV (aucune copie officielle trouvée). Les autres versions lues sont indiquées à chaque source.

---

## Q1. Concurrence et réglementation des marchés de produits : quels leviers ont fait baisser les prix en France ?

### Takeaway
La concurrence est le levier « produits » le mieux identifié. L'entrée de Free Mobile en 2012 a produit le gain le plus net : environ 4,6 Md€ de surplus consommateur sur 2012-2014 (modèle structurel). Les réformes de la loi Macron de 2015 ont des effets mesurés faibles :
- **Notaires :** environ 76 M€ par an d'économies sur les émoluments immobiliers, par calcul comptable. Les baisses de tarifs ne se sont pas nécessairement accompagnées d'une baisse de la rentabilité.
- **Cars et auto-écoles :** aucune évaluation causale des prix.

L'OCDE classe la France **mieux que la moyenne OCDE** sur l'indicateur PMR (réglementation des marchés de produits) d'ensemble. Les marges restantes sont ciblées : professions réglementées sauf notaires, commerce de détail, vente de médicaments, participations de l'État. Selon la simulation OCDE, ramener ces sous-indicateurs à la moyenne OCDE ne rapporterait que +0,5 % de PIB à 10 ans.

### Cited Findings

**Téléphonie mobile : entrée de Free Mobile (2012), levier = attribution d'une 4e licence**
- **Étude :** Bourreau, Sun et Verboven (2021), *AER* 111(11), p. 3459-99. Modèle structurel de demande différenciée et d'oligopole sur données Kantar 2011-2014 (échantillon d'environ 6 000 consommateurs) et données d'antennes ANFR, avec des profits contrefactuels selon les décisions d'entrée et de lancement des marques de combat. Niveau (4), lu (abstract AER ; chiffres dans la version de travail d'avril 2018).
  - L'entrée a accru le surplus consommateur d'environ **4,6 Md€, soit environ 7,7 % du chiffre d'affaires du secteur, sur 2012-2014**. Le gain de bien-être brut total est d'environ **2,2 Md€ (3,7 %)**.
  - Le gain vient surtout de la variété (51 % pour Free, 31 % pour les « marques de combat » des opérateurs en place comme Sosh). La concurrence en prix n'en explique qu'environ 18 %.
  - Les auteurs interprètent la réaction des opérateurs en place comme la rupture d'une semi-collusion tacite.
  - Sources : [AER](https://www.aeaweb.org/doi/10.1257/aer.20190540) ; [version de travail, site de conférence AEA 2019](https://aeaweb.org/conference/2019/preliminary/paper/9e79G689)
- **Prix observés en 2012 (niveau 5, lu).**
  - INSEE : prix des télécommunications −9,5 % en moyenne annuelle 2012, après −2,5 % en 2011 ; prix à la consommation +2,0 % en 2012. [INSEE, moyennes annuelles 2012](https://www.insee.fr/fr/statistiques/fichier/version-html/1563699/moyennes-annuelles2012.pdf)
  - ARCEP : indice des prix mobiles grand public −11,4 % en 2012, −12,6 % pour les contrats post-payés et −28,4 % sur les offres sans terminal. Selon l'ARCEP, le nouvel entrant a aussi accru la concurrence sur les offres avec subvention du terminal. [ARCEP, indice des prix mobiles 2010-2012](https://www.arcep.fr/fileadmin/reprise/observatoire/indice-prix-mobiles/2010-2012/indice-prix-mobiles-2010-2012.pdf)

**Professions du droit (loi Croissance et activité 2015), leviers = liberté d'installation régulée et tarifs orientés vers les coûts**
- **Source :** Autorité de la concurrence, avis n°25-A-09 du 31 juillet 2025, bilan à dix ans (lu). [Avis 25-A-09 (PDF)](https://www.autoritedelaconcurrence.fr/sites/default/files/integral_texts/2025-07/25a09.pdf)
- **Verdict d'ensemble.** « Si les réformes [...] ont produit certains effets positifs, les objectifs du législateur ne peuvent être considérés comme atteints ».
  - Installation : les objectifs sont atteints (offre accrue, accès des femmes et des jeunes diplômés, maillage territorial).
  - Tarifs : constat « plus nuancé ». Les baisses des quatre cycles de révision depuis 2016 « ne s'accompagnent pas nécessairement d'une diminution du taux de résultat », donc pas nécessairement d'un rapprochement des tarifs vers les coûts.
- **Offre de notaires (niveau 5).** Le nombre de notaires a augmenté de 42 % et le nombre d'offices de 52 % entre 2016 et 2023. La densité est passée de 14 à 17 notaires pour 100 000 habitants. 70 % des offices créés s'installent dans des communes déjà pourvues.
- **Gain pour les consommateurs (niveau 4, calcul comptable sur la base DVF).**
  - Émoluments de transaction immobilière : −1,38 % au 1er mars 2016, puis −1,90 % au 1er mars 2020.
  - Économies cumulées sur 2016-2023 : **612 M€**, soit « une hausse du pouvoir d'achat pour les consommateurs d'environ 76 millions d'euros par an ».
- **Dispositif à revoir.** L'Autorité recommande, à long terme, une « baisse automatique et homothétique des tarifs » selon un calendrier prédéfini, jusqu'à 20 % de rentabilité par profession. Exemple de rentabilité régulée excessive : 44,3 %, 41,6 % et 53,5 % pour les greffiers des tribunaux de commerce en 2021-2023.
- **Méthode.** Pour l'effet des créations d'offices sur le chiffre d'affaires des offices existants, l'Autorité utilise l'Alsace-Moselle (hors réforme) comme groupe de contrôle (différence de différences, niveau 3). Ce volet concerne les offices, pas les prix payés par les ménages.

**Autocars librement organisés (« cars Macron »), levier = ouverture des lignes**
- Recette moyenne des liaisons domestiques par passager aux 100 km : 6,4 € HT en 2025, +7 % sur un an après une baisse en 2024, +38 % par rapport à 2019 (prix bas en 2019, dus aux offres promotionnelles).
- Concurrence entre FlixBus et BlaBlaCar : la recette des liaisons sans offre d'autocar alternative dépasse celle des liaisons desservies par les deux opérateurs, mais l'écart s'est fortement réduit : −14 % en 2019, −8 % en 2023, −3 % seulement fin 2025 (échantillon constant). Niveau 5, lu.
- BlaBlaCar a annoncé le 21 avril 2026 son projet de cesser son activité d'autocars à compter du 4 janvier 2027 ; FlixBus pourrait alors rester le seul opérateur national.
- Source : [ART, rapport transport routier de voyageurs 2025](https://www.autorite-transports.fr/wp-content/uploads/2026/06/art_rapport-du-transport-routier-de-voyageurs-et-des-gares-routieres-2025.pdf)
- Je n'ai trouvé aucune évaluation causale de l'effet de l'ouverture sur le prix des trajets interurbains, ni sur le report modal.

**Permis de conduire (réforme 2015-2016), leviers = places d'examen et suppression des frais de présentation**
- Délai moyen entre deux présentations au permis B : 90 jours (2014), 63 jours (2015), 57 jours (2017). Les places supplémentaires passent de 38 700 (2014) à 63 600 (2015).
- Un décret du 1er décembre 2015 interdit les frais de présentation à l'examen ; seul l'accompagnement du candidat peut être facturé, plafonné (pour le permis B, au prix d'une heure de conduite).
- Niveau 5, lu. [Sénat, avis PLF 2018](https://www.senat.fr/rap/l17-108-328-2/l17-108-328-22.html)
- Aucune étude causale de l'effet sur le prix du permis, ni sur celui des plateformes en ligne.

**Grande distribution, levier = autorisation d'implantation des grandes surfaces**
- **Bertrand et Kramarz (2002),** *QJE* 117(4), p. 1369-1413. Les décisions d'autorisation des commissions régionales d'urbanisme commercial (exigées depuis 1974) varient dans le temps et selon les régions (niveau 3, lu : abstracts QJE et NBER).
  - Une dissuasion plus forte de l'entrée a accru la concentration des distributeurs et ralenti l'emploi.
  - Selon la version NBER, l'emploi du commerce de détail pourrait être supérieur de plus de 10 % sans la réglementation. L'étude porte sur l'emploi, pas sur les prix.
  - [NBER w8211, abstract (EconPapers)](https://econpapers.repec.org/RePEc:nbr:nberwo:8211) ; [RePEc QJE](https://econpapers.repec.org/RePEc:oup:qjecon:v:117:y:2002:i:4:p:1369-1413.)
- **Biscourp, Boutin et Vergé (2013),** *Economic Journal* 123(12), p. 1279-1312, sur la loi Galland (1997, interdiction de revente sous le prix facturé) (niveau 3, lu : abstracts).
  - La loi a eu le même effet qu'un prix plancher sectoriel.
  - Après la loi, le lien entre prix et concentration locale s'est nettement affaibli, surtout pour les produits de marque, et la dispersion des prix a baissé.
  - Le document de travail INSEE de 2008 attend une baisse des prix de détail d'une modification ou d'une abrogation, comme en Irlande en 2005.
  - [INSEE G2008/02](https://www.insee.fr/fr/statistiques/1380879) ; [RePEc EJ](https://ideas.repec.org/a/ecj/econjl/v123y2013i12p1279-1312.html)

**Indicateur PMR de l'OCDE (données au 1er janvier 2023 ; fiche révisée en décembre 2025), lu**
- Constat d'ensemble : « In this indicator, France performs better than the average OECD economy ».
- Faiblesses relevées :
  - participations de l'État élevées ;
  - barrières dans certaines professions et dans le commerce de détail ;
  - accès aux marchés publics.
- Les activités professionnelles sont plus réglementées que dans l'OCDE moyenne et présentent de fortes barrières à l'entrée, « except for notaries and civil engineers ». La fiche cite aussi la vente de médicaments au détail.
- [OCDE, fiche PMR France](https://oecd.org/content/dam/oecd/en/topics/policy-sub-issues/product-market-regulation/France_PMR%20country%20note.pdf)
- **Simulation OCDE (Étude France 2026, tableau 1.7, niveau 4, lu).**
  - Scénario : ramener à la moyenne OCDE, en cinq ans, les sous-indicateurs PMR « intervention de l'État » et « obstacles à l'entrée dans les services ».
  - Effet : **+0,5 % de PIB à 10 ans et +0,7 % à 25 ans**.
  - Réformes citées : examens locaux pour les professionnels étrangers, honoraires minimaux obligatoires, adhésion obligatoire à un ordre (avocats, notaires, experts-comptables, architectes).
  - [OCDE, Études économiques : France 2026 (PDF FR)](https://www.oecd.org/content/dam/oecd/fr/publications/reports/2026/06/oecd-economic-surveys-france-2026_9d9a60a5/65cc698e-fr.pdf)

### Inferences
- **Hiérarchie des gains.** Ordres de grandeur, avec un revenu disponible brut des ménages (et ISBLSM) de 1 624 à 1 950 Md€ par an sur 2021-2025 ([Eurostat nasa_10_nf_tr](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nasa_10_nf_tr?geo=FR&na_item=B6G&sector=S14_S15&direct=PAID&unit=CP_MEUR&sinceTimePeriod=2021&format=JSON&lang=EN), lu) :
  - Free Mobile : environ 1,5 Md€ par an de surplus consommateur, soit autour de 0,1 % du revenu disponible.
  - Tarifs notariaux : environ 76 M€ par an, soit environ 0,005 %.
  - L'ouverture d'un marché oligopolistique à un entrant agressif a donc produit un effet au moins dix fois supérieur aux baisses de tarifs réglementés.
- **Ce qui conteste l'effet prix des tarifs réglementés.** L'Autorité elle-même : les baisses n'ont pas nécessairement réduit la rentabilité. La rente des professions réglementées tient davantage au mode de révision des tarifs qu'au nombre de professionnels.
- **Ce qui manque pour juger de l'ampleur.** Bourreau et al. attribuent l'essentiel du gain à la variété, pas au prix. Un indice des prix (INSEE ou ARCEP) capte mal ce gain, ce qui joue dans les deux sens pour l'indicateur « pouvoir d'achat ». Et la consolidation à trois opérateurs reste une menace qui annulerait le gain (inférence).
- **Indicateur PMR.** La France n'étant pas « sur-réglementée » en moyenne, le levier concurrence est sectoriel : télécoms et fixe, distribution, pharmacie, professions du chiffre et du droit. Ce n'est pas un levier macro majeur. Cela contredit l'idée reçue d'une France globalement verrouillée.

### Gaps
- **Score PMR d'ensemble chiffré :** non relevé (la fiche OCDE lue ne le donne que sous forme de graphique).
- **Évaluations non trouvées :**
  - évaluation causale du prix des cars Macron ou des auto-écoles après 2015 ;
  - évaluation de la loi de modernisation de l'économie (LME, 2008) sur les prix alimentaires ;
  - rapport du comité de suivi de la loi Macron (France Stratégie).

---

## Q2. Productivité : quels instruments ont un effet causal (diffusion du numérique, CIR, innovation, management) ?

### Takeaway
- **Crédit d'impôt recherche (CIR).**
  - Coût : environ 8 Md€ en 2024.
  - Effet causal modeste : environ 1 € de R&D par euro de crédit en moyenne, concentré sur les PME (1,4 € contre 0,4 € pour les grandes).
  - Aucun effet significatif mesuré sur les brevets, la valeur ajoutée ou l'investissement, sauf l'investissement immatériel. Le levier est donc son ciblage (taux réduit plus tôt pour les grandes entreprises), pas son volume.
- **Diffusion du numérique.** Les preuves causales françaises portent sur l'investissement, pas encore sur la productivité. Le suramortissement numérique et robotique de 2019-2020 a fait progresser l'investissement des PME industrielles de 12 à 14 % (différence de différences), sans effet démontré sur la productivité à court terme.
- **Management.** La meilleure preuve est un essai randomisé indien (+17 % de productivité). Aucune preuve française de ce type n'a été trouvée.
- **Recommandations du CNP 2026.** Elles reposent surtout sur de l'observationnel.

### Cited Findings

**Crédit d'impôt recherche**
- **CNEPI, avis de juin 2021 (lu).** Coût budgétaire supérieur à 6 Md€ par an, et créance de 6,8 Md€ en 2018. L'étude IPP-PSE (Bach, Bozio, Guillouzouic, Malgouyres, Serrano-Velarde, 2021) compare les trajectoires autour de la réforme de 2008 des entreprises entrées dans le dispositif en 2004-2007 (niveau 3 ; la CNEPI la qualifie de « régression sur discontinuité », il s'agit d'une étude d'événement). Effets de court terme mesurés :
  - heures des ingénieurs : environ +2 % ;
  - probabilité d'employer des ingénieurs accrue, mais l'ensemble de la masse salariale augmente avec la créance (effet non spécifique à la R&D) ;
  - « pas d'impact significatif sur la probabilité de déposer un brevet », ni sur la valeur ajoutée ;
  - pas d'effet sur l'investissement total, mais un effet positif sur l'investissement immatériel ;
  - effets positifs pour les micro-entreprises et les PME, aucun effet significatif pour les ETI et les grandes entreprises ;
  - selon l'étude NEOMA (Lhuillery et al. 2021), la R&D des groupes étrangers en France ne s'est que faiblement accrue (« une certaine perte d'attractivité ») et le CIR ne semble pas être le critère décisif de localisation de la R&D des grands groupes.
  - Sources : [CNEPI 2021, rapport PDF](https://www.strategie-plan.gouv.fr/files/files/Publications/2021/0601%20CNEPI/fs-2021-rapport-cnepi-cir-juin.pdf) ; [page France Stratégie](https://www.strategie-plan.gouv.fr/publications/evaluation-credit-dimpot-recherche-rapport-cnepi-2021)
- **OCDE, travaux sur sept pays cités par la CNEPI (niveau 4/5, lu via la CNEPI).** Un euro de dépense fiscale entraîne environ un euro de R&D. Le ratio est plus faible en France, mais proche de 1 hors grandes entreprises. [CNEPI 2021](https://www.strategie-plan.gouv.fr/files/files/Publications/2021/0601%20CNEPI/fs-2021-rapport-cnepi-cir-juin.pdf)
- **OCDE, Étude France 2026 (lu).**
  - Coût du CIR : 1,8 Md€ en 2007, près de 8 Md€ en 2024.
  - Effet d'entraînement : 1 € d'aide fiscale génère 1,4 € de R&D dans les petites entreprises contre 0,4 € dans les grandes (Appelt et al. 2023).
  - Brevets : selon le CAE (Aghion, Chanut et Jaravel 2022), 1 M€ de CIR dirigé vers des TPE est associé à 1,165 brevet, contre 0,464 vers les grandes entreprises (corrélation avec contrôles, pas un effet causal).
  - Recommandation : abaisser le seuil de 100 M€ au-delà duquel s'applique le taux réduit.
  - Simulation : « renforcer l'efficacité » des incitations à la R&D (+0,5 point de dépense de R&D sur 10 ans) donne **+0,1 % de PIB à 10 ans et +0,8 % à 25 ans** (niveau 4).
  - Sources : [OCDE France 2026 (PDF FR)](https://www.oecd.org/content/dam/oecd/fr/publications/reports/2026/06/oecd-economic-surveys-france-2026_9d9a60a5/65cc698e-fr.pdf) ; [CAE Focus 090](https://cae-eco.fr/static/pdf/cae_Focus090.pdf) (lu)
- **Référence internationale.** Dechezleprêtre, Einiö, Martin, Nguyen et Van Reenen (2023), *AEJ: Economic Policy* 15(4), p. 486-521. Discontinuité aux seuils de taille PME du crédit R&D britannique (modifiés en août 2008), niveau 3, lu.
  - Effets significatifs sur la R&D et sur les brevets pondérés par leur qualité, persistants jusqu'à sept ans, avec des retombées sur les entreprises technologiquement proches.
  - Les effets se concentrent sur les entreprises financièrement contraintes.
  - La version de travail (CEP DP1413, révisée en avril 2022) estime qu'environ 2 $ de R&D privée ont été induits par dollar d'argent public sur 2006-2011 (ratio agrégé d'environ 1,3 dans le calcul détaillé).
  - [AEJ Policy](https://www.aeaweb.org/doi/10.1257/pol.20200739) ; [LSE DP1413](https://researchonline.lse.ac.uk/id/eprint/66428/7/dp1413.pdf)

**Diffusion du numérique et de la robotique**
- **DGE, document de travail n°01, avril 2026 (lu).** Suramortissement de 40 % pour les équipements numériques et robotiques des PME industrielles (2019-2020).
  - Méthode : différence de différences, PME éligibles contre ETI non éligibles, données FARE 2015-2022 (niveau 3).
  - Résultat : investissement en matériel et outillage **+12 à 14 %**, « sans évidence d'un simple déplacement temporel ». Mais « l'effet sur la productivité du travail demeure incertain à court terme ».
  - Taille : investissement total aidé d'environ 350 M€, dont 283 M€ par les PME.
  - Robots : en 2022, 26 % des entreprises manufacturières françaises d'au moins 10 salariés en utilisent, contre 18 % dans l'UE (enquête TIC de l'INSEE).
  - [DGE, Thema 40](https://www.entreprises.gouv.fr/files/files/Publications/2026/themas/thema-40-suramortissement-document-travail.pdf)
- **Italie, plan Transition 4.0 (évaluation Banca d'Italia et ministère de l'Économie, avec le MIMIT, mai 2026, période 2020-2023, niveau 3, lu).**
  - Investissement additionnel de 13 à 22 % de l'investissement corporel observé ; chaque euro de crédit mobilise 1,5 à 2 € d'investissement.
  - Effets limités sur la productivité pour les micro et petites entreprises, aucun effet positif pour les plus grandes.
  - Sur le plan précédent, Industria 4.0 (2017, suramortissements), Cefis et al. (2025, *Journal of Technology Transfer*), en différence de différences, trouvent des gains de productivité du travail hétérogènes selon la taille, le secteur et l'incitation.
  - [Banca d'Italia](https://www.bancaditalia.it/media/notizia/final-report-on-the-transition-4-0-plan-an-assessment-of-investment-employment-and-productivity-effects/) ; [rapport (MIMIT)](https://www.mimit.gov.it/images/stories/documenti/allegati/Valutazione_transizione_40_ENG_5_maggio_2026.pdf) ; [Cefis et al.](https://ideas.repec.org/a/kap/jtecht/v50y2025i5d10.1007_s10961-024-10179-2.html)
- **Simulation OCDE 2026 (tableau 1.7, niveau 4, lu).** « Adoption accrue des technologies numériques et de l'IA » : **+0,8 % de PIB à 10 ans et +1,1 % à 25 ans**. [OCDE France 2026](https://www.oecd.org/content/dam/oecd/fr/publications/reports/2026/06/oecd-economic-surveys-france-2026_9d9a60a5/65cc698e-fr.pdf)

**Qualité du management**
- **Bloom, Eifert, Mahajan, McKenzie et Roberts (2013),** *QJE* 128(1), p. 1-51. Conseil en management gratuit attribué au hasard à des usines textiles indiennes (essai randomisé, niveau 2, lu : abstract QJE et fiche J-PAL).
  - Productivité **+17 % la première année** (qualité, efficacité, stocks) ; ouverture de nouvelles usines dans les trois ans.
  - Petit échantillon : 17 entreprises textiles près de Mumbai, 28 usines au total.
  - [QJE, abstract (EconPapers)](https://econpapers.repec.org/RePEc:oup:qjecon:v:128:y:2013:i:1:p:1-51) ; [J-PAL, fiche d'évaluation](https://www.povertyactionlab.org/print/pdf/node/1738?lang=en)

**Conseil national de productivité, 6e rapport (juillet 2026), lu**
- **Recommandations du chapitre 1 :**
  1. « Compléter le soutien à l'innovation par une politique explicite de diffusion ». Les outils existants (CIR, Bpifrance) restent orientés vers la production de connaissances, tandis que les outils de diffusion (pôles de compétitivité, SATT, IRT-ITE) disposent de moyens « relativement limités ». Le CNP demande un rééquilibrage.
  2. Renforcer les capacités d'absorption des entreprises : capital humain, actifs immatériels, formation des salariés et des dirigeants.
  3. Cibler les entreprises « suiveuses » selon leur hétérogénéité.
  4. Mieux articuler les instruments amont (innovation) et aval (diffusion).
- **Autres recommandations :**
  - chapitre 2 : emploi des seniors, formation continue (hors périmètre) ;
  - chapitre 3 : part minimale de R&D dans les dépenses de défense, dualité civil-militaire, préférence européenne.
- **Diagnostic :** la perte de productivité post-Covid a été « moins importante qu'initialement estimé » après révisions.
- [CNP 2026, rapport](https://www.strategie-plan.gouv.fr/files/files/Publications/2026/2026-07-01%20-%20CNP%20-%20Rapport%20et%20NS/CNP-2026-Sixi%C3%A8me-Rapport-1juillet15h-FINAL-COUV.pdf)

### Inferences
- **Le CIR comme levier de pouvoir d'achat.** L'effet causal passe par la R&D des PME. Le gain de PIB simulé est faible à 10 ans (+0,1 %). Le levier actionnable est le barème (seuil du taux réduit, plafonnement pour les grands groupes), qui libère aussi des marges budgétaires. Sur 8 Md€, une réallocation vers les instruments de diffusion recommandés par le CNP est concevable. Mais aucune étude causale française ne mesure l'effet des pôles de compétitivité, SATT ou IRT sur la productivité.
- **Diffusion du numérique : de l'investissement, pas encore de la productivité.** Deux quasi-expériences, en France et en Italie, montrent qu'un avantage fiscal ciblé déplace l'investissement. Aucune ne montre encore de gain de productivité, ni a fortiori de salaire. Le maillon causal investissement → productivité → salaire reste non démontré pour ces instruments.
- **Désaccord à documenter.** Un argument fréquemment opposé à toute réforme du CIR est l'attractivité pour la R&D étrangère. L'OCDE répond que « les éléments disponibles ne permettent pas, à ce stade » d'évaluer ce risque, et qu'une étude (Lhuillery et al. 2021) suggère que la réforme de 2008 n'a pas donné lieu à un afflux significatif d'investissements étrangers.

### Gaps
- Aucune évaluation causale française des instruments de diffusion (France Num, chèque numérique 2021, pôles de compétitivité, IRT) ni d'une formation au management des PME n'a été trouvée.
- La page du Trésor de septembre 2026 sur le numérique n'a pas pu être lue (site injoignable) : le diagnostic chiffré du Trésor sur le retard de productivité lié au numérique a donc été retiré de cette note.
- Le rapport IPP 2021 lui-même n'a pas été ouvert (renvoie du HTML) : les chiffres viennent de la synthèse de la CNEPI.

---

## Q3. Coût du logement : quels instruments changent causalement loyers et prix ?

### Takeaway
Quatre familles de leviers ont une évaluation causale en France :
- **Encadrement des loyers :** baisse des loyers de 2 à 4 % en moyenne les premières années selon la mission Chapelle-Fack ; l'APUR estime 5 à 5,2 % sur juillet 2019-juin 2024 à Paris, un effet croissant avec le temps, et environ 5,2 % sur six villes (différence de différences). L'effet est mal ciblé, l'État en finance environ un tiers par des moindres recettes fiscales, et l'effet sur l'offre n'est pas mesurable à ce stade.
- **Défiscalisation de l'investissement locatif (Scellier, Robien, Borloo) :** le Scellier s'est capitalisé dans le prix des terrains (+8 à 10 %). La suppression du Robien et du Borloo a freiné les prix sans réduire la construction.
- **Aides au logement (APL) :** elles sont en partie captées par les loyers, à hauteur d'environ 78 % dans les années 1990.
- **Hausse de la constructibilité (upzoning) :** les preuves sont étrangères (Auckland : loyers des 3 pièces inférieurs de 22 à 35 % à un contrefactuel). Aucune étude française n'a été trouvée.

### Cited Findings

**Encadrement des loyers (loi ELAN, expérimentation depuis 2019 à Paris)**
- **APUR, juin 2025 (Breuillé, Grivault, Morin, Regnaud), lu.** Différence de différences sur les annonces SeLoger de janvier 2018 à juin 2024, avec groupe de contrôle de villes de province (niveau 3).
  - Paris : l'encadrement a modéré la hausse des loyers **de 5 à 5,2 % entre juillet 2019 et juin 2024**. L'effet croît avec l'ancienneté du dispositif (−5,9 % sur juillet 2022-juin 2023, −8,2 % sur juillet 2023-juin 2024) et est beaucoup plus fort pour les studios. Sans dépassements ni compléments de loyer, la baisse aurait été de 9,8 à 10,2 %.
  - Six villes encadrées (Paris, Lille, Lyon, Villeurbanne, Bordeaux, Montpellier), traitement échelonné : environ −5,2 %.
  - L'étude précédente (avril 2024, avec Le Gallo) trouvait −3,7 à −4,2 % sur juillet 2019-juin 2023, et −2,8 à −3,1 % sur juillet 2019-mai 2021.
  - Part des annonces au-dessus du loyer de référence majoré : 43,2 % entre juillet 2023 et juin 2024, en hausse de 6 points par rapport à juillet 2021-juin 2022 (38 % en 2022-2023 selon l'étude de 2024). Entre juillet 2023 et juillet 2024, 51 % des annonces de meublés dépassent le plafond, contre 32,7 % des non-meublés.
  - L'OLAP relève que 32 % des baux de 2023 dépassent le plafond, d'un dépassement moyen de 14,2 %.
  - Offre locative : « aucune baisse durable du nombre d'annonces ne semble directement imputable » à l'encadrement.
  - [APUR, rapport 2025](https://www.apur.org/sites/default/files/2025-06/rapport-impact_encadrement_loyers_paris.pdf)
- **Chapelle et Fack, rapport de la mission d'évaluation, mai 2026, lu (niveau 3, plus une microsimulation fiscale de niveau 4).**
  - Effet : « baisse des loyers, estimée entre 2 et 4 % en moyenne pour les premières années ».
  - Redistribution mal ciblée : « une part substantielle des gains bénéficie à des ménages appartenant aux centiles élevés de revenu », surtout à Paris.
  - Coût budgétaire : « pour un euro de baisse de loyer, environ un tiers est financé par l'État via une baisse des recettes fiscales ».
  - Offre : baisse des annonces à court terme dans certains territoires, sans pouvoir dire s'il s'agit d'une contraction réelle.
  - Recommandations : en cas de maintien, durée limitée et activation conditionnée ; un répertoire national des loyers ; des politiques d'offre ; des « instruments fiscaux plus directement ciblés sur la rente foncière ».
  - [Rapport Chapelle-Fack (PDF, hébergé par la CLCV)](https://www.clcv.org/storage/app/media/RAPPORT%20FACK%20CHAPELLE.pdf)
- **Désaccords.**
  - La revue de littérature de l'APUR cite des effets d'offre contradictoires en Catalogne : réduction de l'offre selon Monras et Montalvo (2022), pas de réduction selon Jofre-Monseny et al. (2023).
  - L'expérimentation expire le 23 novembre 2026 (loi ELAN prolongée par la loi 3DS ; lu dans l'APUR et le rapport Chapelle-Fack).

**Défiscalisation de l'investissement locatif neuf**
- **Bono et Trannoy (2019),** *Économie et Statistique* 507-508. Différence de différences à la frontière des zones éligibles au Scellier, base BNDP 2004-2010 (niveau 3, lu).
  - Prix des terrains à bâtir : +7 €/m² la première année, +8 à 9 €/m² en 2009-2010, soit **+8 % la première année et +9 à 10 % au bout de deux ans**.
  - Environ +25 % en deux ans dans la grande région Méditerranée.
  - [INSEE](https://www.insee.fr/fr/statistiques/4173172) ; [PDF](https://insee.fr/fr/statistiques/fichier/4173172/507-508_Bono-Trannoy-FR.pdf)
- **Chapelle, Vignolles et Wolf (2018),** *Annals of Economics and Statistics* (130), p. 101-131. Expérience naturelle : suppression du Robien et du Borloo dans une partie du territoire (niveau 3, lu : abstract).
  - La suppression a ralenti les prix et réduit la vacance des logements neufs, **sans réduire la production**.
  - Le profil de revenu des locataires est inchangé.
  - [RePEc](https://ideas.repec.org/a/adr/anecst/y2018i130p101-131.html)

**Aides personnelles au logement**
- **Fack (2006),** *Labour Economics* 13(6), p. 747-771. Expérience naturelle : extension des aides (« bouclage ») au début des années 1990 (niveau 3, lu via la Banque de France ; référence vérifiée sur EconPapers).
  - Hausse des loyers égale à **78 % des aides**, sans augmentation constatée de la qualité (chiffre rapporté par la Banque de France ; l'article de 2005 dans *Économie et Statistique* porte sur la même recherche).
  - [Banque de France, Bloc-notes Éco](https://www.banque-france.fr/fr/publications-et-statistiques/publications/aides-au-logement-un-moindre-effet-haussier-sur-les-loyers-si-loffre-sajuste) ; [INSEE, Économie et Statistique 381](https://www.insee.fr/fr/statistiques/1376573)
- **Grislain-Letrémy et Trevien (2014),** *Insee Analyses* n°19. Discontinuité de barème entre zones II et III, enquête « Loyers et charges » (niveau 3, lu).
  - Des aides plus élevées poussent les loyers privés à la hausse, sans effet sur la qualité ni sur le nombre de logements offerts.
  - Leur suite de long terme (Banque de France, WP 886, septembre 2022) trouve une hausse durable des loyers, accompagnée d'une hausse du nombre de logements et sans effet sur la qualité ; pour les petits logements, les loyers ont cessé d'augmenter significativement et l'offre d'une pièce a augmenté.
  - [INSEE IA 19](https://www.insee.fr/fr/statistiques/1521337) ; [BdF WP 886](https://www.banque-france.fr/system/files/2023-01/wp886.pdf)

**Hausse de la constructibilité (upzoning), preuves étrangères**
- **Auckland, 2016 (niveau 3, lu).**
  - Construction : Greenaway-McGrevy et Phillips (2023, *Journal of Urban Economics* 136), par une approche quasi-expérimentale tenant compte des déplacements de construction, trouvent une forte stimulation de la construction ; l'effet reste significatif même avec des déplacements invraisemblablement élevés.
  - Loyers : un contrôle synthétique estime les loyers des 3 pièces, six ans après, **de 22 à 35 % inférieurs** au contrefactuel (2 pièces : 14 à 22 %). La synthèse publiée par *Cityscape* (HUD, 2024) retient des loyers qui auraient été 28 % plus élevés sans la réforme.
  - Lower Hutt (agglomération de Wellington) : les réformes de zonage ont eu un effet important sur les mises en chantier (pas de chiffre de loyers).
  - Limite : preuves néo-zélandaises seulement.
  - [Auckland WP016](https://cdn.auckland.ac.nz/assets/business/about/our-research/research-institutes-and-centres/Economic-Policy-Centre--EPC-/WP016.pdf) ; [JUE (tiré à part Cowles)](https://cowles.yale.edu/sites/default/files/2024-02/p1863.pdf) ; [HUD Cityscape](https://www.huduser.gov/portal/sites/default/files/periodicals/cityscape/vol26num2/ch20.pdf)

### Inferences
- **Les leviers « demande » se capitalisent dans les prix.** Les aides au logement et le Scellier transfèrent une part importante de l'aide aux propriétaires (environ 78 % pour les APL dans les années 1990, +8 à 10 % sur les terrains). La suppression du Robien et du Borloo a freiné les prix sans réduire la production. Un euro retiré de ces niches ne détruit donc pas forcément un logement.
- **L'encadrement est un transfert, pas un gain de pouvoir d'achat national.** Il déplace environ 2 à 5 % de loyer, dont un tiers payé par le contribuable, souvent vers des locataires aisés à Paris. Son coût d'efficacité à long terme n'est pas mesuré.
- **Les leviers d'offre restent les seuls à pouvoir faire baisser le coût du logement de façon durable** (densification, règles des plans locaux d'urbanisme, foncier). Leur preuve causale est étrangère et forte (Auckland), mais absente pour la France. C'est le principal trou de la littérature française.
- **Désaccord.** L'APUR met en avant l'effet prix mesuré, croissant avec le temps (5 % sur 2019-2024, 8,2 % la dernière année). Chapelle-Fack, s'appuyant sur la littérature internationale, mettent en avant les effets possibles de long terme (rotation, mauvaise allocation, évitement), qu'ils n'ont pas pu mesurer. Les deux trouvent une baisse de quelques pour cent (2 à 4 % en moyenne les premières années pour Chapelle-Fack, 5 à 5,2 % sur cinq ans pour l'APUR).

### Gaps
- Aucune étude économétrique de la suppression du coefficient d'occupation des sols (loi ALUR 2014) ni des objectifs de la loi SRU sur la construction et les prix n'a été trouvée.
- La taxe foncière (capitalisation, effet sur l'offre) n'a pas été recherchée faute de budget.
- La note IPP n°125 (mai 2026) renvoie toujours une erreur 404 ; le rapport complet a été lu à la place.
- Pinel : les deux études trouvées (Levy 2022, papier de conférence NBER, serveur injoignable ; Daly 2025, préprint non publié) ont été retirées faute de source lue et blue chip. L'effet du Pinel sur la construction reste non documenté ici.

---

## Q4. Énergie : effet du bouclier tarifaire de 2022-2023 sur l'inflation et le pouvoir d'achat

### Takeaway
- **Effet sur l'inflation.** Le bouclier tarifaire (électricité, gaz) et la remise à la pompe ont **divisé par deux** l'effet de la flambée énergétique sur l'inflation : 3,1 points au lieu de 6,2 entre le 2e trimestre 2021 et le 2e trimestre 2022 (modèle entrées-sorties de l'INSEE).
- **Gain par personne en 2022.** Environ 420 € en moyenne (340 € de bouclier, 80 € de remise).
- **Ciblage.** En euros, le dispositif a davantage profité aux plus aisés (630 € pour les 20 % les plus aisés, contre 300 € pour les 20 % les plus modestes). En pourcentage du niveau de vie, il a davantage profité aux plus modestes (+2,6 % pour le 1er dixième, contre +1,2 % pour le dernier).
- **Coût.** Les sources divergent : 26,3 Md€ bruts pour les seuls boucliers selon la CRE, 72 Md€ bruts pour l'ensemble des aides énergie de 2021 à 2024 selon la Cour des comptes.

### Cited Findings
- **INSEE Analyses n°75 (septembre 2022), lu.** Simulation avec le modèle entrées-sorties Avionic (niveau 4).
  - L'énergie a contribué pour 3,1 points à l'inflation de 5,3 % entre le 2e trimestre 2021 et le 2e trimestre 2022 : deux tiers d'effet direct, un tiers d'effet indirect par les coûts des entreprises.
  - Sans bouclier, l'inflation aurait été « 3,1 points plus élevée » : effet de l'énergie de 6,2 points au lieu de 3,1, dont 2,2 points d'effet indirect au lieu de 1,0.
  - Électricité, gaz et combustibles : +19,0 % avec bouclier, +55,8 % sans.
  - L'énergie pèse 12,7 % des dépenses du premier dixième contre 9,5 % du dernier.
  - Le bouclier réduit l'inflation de 3,5 points pour les trois premiers dixièmes de niveau de vie et pour les plus de 70 ans, contre 2,8 pour le dernier dixième et 3,1 en moyenne.
  - L'estimation de 3,1 points « pourrait donc être vue comme un minorant », car elle n'intègre pas explicitement les revalorisations salariales et l'indexation du SMIC ; l'INSEE juge l'omission peu dommageable à l'horizon d'un an.
  - [INSEE IA 75](https://www.insee.fr/fr/statistiques/6524161) ; [PDF](https://insee.fr/fr/statistiques/fichier/6524161/ia75.pdf)
- **INSEE, France portrait social 2023, dossier 2, lu.** Microsimulation Ines et module de taxation indirecte (niveau 4).
  - Choc d'inflation 2021-2022 : environ 1 320 € de dépenses supplémentaires par personne, de 790 € (1er dixième, −7,5 % du niveau de vie) à 2 250 € (dernier dixième, −3,6 %).
  - Le système socio-fiscal et les mesures d'urgence ont absorbé plus de 40 % des pertes des 30 % les plus modestes.
  - Chauffage et électricité : dépenses +22 % en 2022, +46 % sans bouclier.
  - Sans aides, la hausse des dépenses d'énergie aurait été de 940 € par personne, soit 420 € de plus. Le gain se décompose en **340 € de bouclier et 80 € de remise**.
  - En euros : 630 € pour les 20 % les plus aisés, 300 € pour les 20 % les plus modestes.
  - En % du niveau de vie : +2,6 % pour le 1er dixième, +1,7 % pour le 5e, +1,2 % pour le dernier.
  - « Le bouclier tarifaire et la remise à la pompe n'ont pas compensé totalement les dépenses additionnelles de l'année, quel que soit le niveau de revenu. »
  - [INSEE FPS 2023 D2](https://www.insee.fr/fr/statistiques/fichier/7666911/FPORSOC23-D2.pdf)
- **Coût (lu).**
  - Commission de régulation de l'énergie (communiqué du 23 juillet 2024) : coût brut des boucliers électricité et gaz de 26,3 Md€ (21,5 pour l'électricité, 4,8 pour le gaz), presque entièrement en 2022-2023 ; 20,4 Md€ nets, après 5,9 Md€ de recettes des énergies renouvelables pour l'État. [CRE, communiqué](https://cre.fr/fileadmin/Documents/Communiques_de_presse/2024/240723_CP_CSPE.pdf)
  - Cour des comptes (rapport de mars 2024) : coût brut de près de 72 Md€ pour l'ensemble des mesures exceptionnelles depuis l'automne 2021, et un besoin de financement net de l'État de 36 Md€ sur 2021-2024. Les mesures sont « majoritairement destinées aux ménages et, pour l'essentiel, non ciblées en fonction des revenus » ; la Cour appelle à renforcer les contrôles de la CRE et de l'ASP face au risque de surcompensation. [Cour des comptes, synthèse](https://www.ccomptes.fr/fr/publications/les-mesures-exceptionnelles-de-lutte-contre-la-hausse-des-prix-de-lenergie) ; [rapport (PDF, vie-publique)](https://www.vie-publique.fr/files/rapport/pdf/293446.pdf)
  - Les périmètres diffèrent (boucliers seuls ou toutes aides, brut ou net de recettes liées aux prix de l'énergie) : les montants ne sont pas comparables entre eux.

### Inferences
- **Effet de premier ordre réel, mais temporaire et mal ciblé.** Le bouclier est le levier le mieux chiffré sur le pouvoir d'achat de court terme : environ 420 € par personne en 2022. Il protège davantage les modestes en pourcentage, mais il est non ciblé en euros et c'est un transfert financé par la dette : il ne crée pas de pouvoir d'achat durable.
- **Effet de second ordre.** En réduisant l'inflation mesurée, le bouclier a réduit les revalorisations indexées (SMIC, prestations). Une partie du gain apparent a donc été reprise par une moindre indexation. Cet effet n'est pas chiffré dans les sources lues (inférence).
- **Coût par euro de pouvoir d'achat.** 420 € par personne pour environ 68 M d'habitants au 1er janvier 2022 ([Eurostat demo_gind](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/demo_gind?geo=FR&indic_de=JAN&time=2022&format=JSON&lang=EN), lu), soit environ 29 Md€ en 2022 (calcul indicatif, majorant : le champ de l'INSEE est la France métropolitaine). C'est cohérent avec l'ordre de grandeur de la CRE et de la Cour des comptes. Les 1 320 € de dépenses supplémentaires par personne sont mesurés avec le bouclier : sans lui, le choc aurait été d'environ 1 740 €, dont le bouclier et la remise ont évité environ un quart (calcul indicatif).

### Gaps
- Aucune évaluation ex post (quasi-expérimentale) n'a été trouvée : toutes les estimations sont des simulations à consommation inchangée, qui ignorent les effets volume (sobriété) et l'effet sur l'indexation.
- Les publications de la DG Trésor sur l'incidence du bouclier n'ont pas pu être consultées (site injoignable).

---

## Q5. Partage de la valeur : effet causal de l'intéressement, de la participation et de la prime de partage de la valeur (PPV) sur la rémunération

### Takeaway
- **Participation obligatoire.** Son abaissement à 50 salariés en 1990 (quasi-expérience) ne réduit pas la part des salaires dans la valeur ajoutée. Il redistribue les profits excédentaires vers les moins qualifiés : la part des revenus du travail augmente de 1,8 point dans les entreprises concernées, sans effet significatif sur la productivité.
- **Primes exonérées (Pepa, PPV).** L'INSEE estime leur effet d'aubaine, par des méthodes observationnelles, entre 15 et 40 % pour la Pepa de 2019 (15 % par appariement d'établissements, 40 % en première estimation macro, sans doute surestimée) et à environ 30 % en première analyse pour la PPV de 2022. Une partie de la prime remplace donc une hausse de salaire qui aurait eu lieu de toute façon.

### Cited Findings
- **Nimier-David, Sraer et Thesmar.** Variation du seuil de la participation obligatoire en 1990, ramené de 100 à 50 salariés ; analyse de *bunching* et différence de différences (niveau 3, lu : abstract NBER et CAE Focus des auteurs). Version publiée : *QJE* 141(3), p. 2205-2267, selon EconPapers.
  - La part des salaires dans la valeur ajoutée n'est pas affectée : pas de substitution entre participation et salaire.
  - La part des revenus du travail augmente de 1,8 point et la part des profits baisse de 1,4 point.
  - Pas d'effet significatif sur l'investissement ni sur la productivité globale des facteurs.
  - La rémunération totale des moins qualifiés augmente et celle des plus qualifiés est inchangée : pour les ingénieurs et cadres, les salaires « ont tendance à baisser » pour compenser la participation.
  - [NBER w31804, abstract (EconPapers)](https://econpapers.repec.org/RePEc:nbr:nberwo:31804) ; [CAE Focus 100 (juillet 2023)](https://cae-eco.fr/static/pdf/focus-100-participation-230719.pdf)
- **INSEE, prime exceptionnelle de pouvoir d'achat (Pepa) 2019 (juillet 2020, niveau 5, lu).**
  - Les établissements versants ont vu leur salaire hors prime progresser d'environ 0,4 point de moins que les autres entre les premiers trimestres 2018 et 2019.
  - Première estimation, macroéconomique : sur 1,4 point de hausse du salaire moyen par tête imputable à la prime, environ 40 % (0,6 point) relèverait de l'effet d'aubaine, pour un effet net d'environ 0,8 point. L'INSEE demande de la considérer « avec précaution » : les effets d'aubaine sont « vraisemblablement de moindre ampleur ».
  - Estimation par appariement d'établissements : effet d'aubaine de 0,3 point, soit environ 15 % des 2,3 points imputables à la prime.
  - [INSEE 4506077](https://www.insee.fr/fr/statistiques/4506077)
- **INSEE, Note de conjoncture de mars 2023, éclairage PPV (niveau 5, lu).**
  - Près de 5 millions de salariés ont reçu une PPV en 2022, pour 806 € en moyenne. Versements : 4,1 Md€ au second semestre 2022, dont 1,7 Md€ en décembre.
  - Le faible dynamisme du salaire de base au 4e trimestre suggère un effet d'aubaine. Sans la PPV, les employeurs auraient versé autrement une partie de la prime, « estimée en première analyse à environ 30 % » (0,4 point sur 1,4). La marge d'erreur « demeure importante ».
  - L'INSEE note que ce chiffre se situe dans la fourchette de son estimation précédente pour la Pepa, « comprise entre 15 % et 40 % ». (Un amendement à l'Assemblée attribue cette fourchette à la Pepa et à la PPV ; chez l'INSEE, elle porte sur la Pepa.)
  - [INSEE NdC mars 2023](https://www.insee.fr/fr/statistiques/fichier/6967902/ndc-mars-2023-ecl-ppv.pdf)
- **Volumes récents (lu).** PPV versées : 1,2 Md€ au premier semestre 2025, après 1,0 Md€ au premier semestre 2024 ; versements stables sur un an au 3e trimestre 2025, sans contribution à l'évolution du salaire moyen par tête. En 2024, la baisse des montants de PPV avait pesé sur le salaire moyen par tête. [INSEE NdC déc. 2025](https://www.insee.fr/fr/statistiques/fichier/8684405/ndc-dec-2025-salaires.pdf)
- La revue de littérature de France Stratégie (mars 2025) est déjà sourcée dans les notes précédentes.

### Inferences
- **Deux instruments à ne pas confondre.**
  - La participation obligatoire (règle légale de partage des profits excédentaires) est causalement redistributive vers le bas de l'entreprise et ne détruit pas le salaire de base. C'est l'une des rares preuves quasi-expérimentales françaises de hausse de rémunération des moins qualifiés sans coût de productivité.
  - Les primes exonérées (Pepa, PPV) relèvent du levier fiscal. Elles ont un effet d'aubaine estimé entre 15 et 40 % et un coût fiscal et social (exonérations de cotisations), et elles créent des « vases communicants » avec le salaire. Leur effet sur le pouvoir d'achat durable est faible.
- **Désaccord.**
  - Selon l'INSEE, la PPV se substitue en partie au salaire de base ; elle est exonérée de cotisations sociales (dans la limite de 6 000 € par salarié et par an).
  - Le résultat de Nimier-David et al. (pas de substitution au salaire en moyenne) ne se transpose pas aux primes facultatives.

### Gaps
- Aucune estimation quasi-expérimentale de la substitution PPV-salaire n'a été trouvée, et aucune publication INSEE ou DARES de 2024-2026 dédiée.
- Aucune évaluation n'a été trouvée des dispositifs de partage de la valeur visant les entreprises de moins de 50 salariés.

---

## Q6. Le camp « demande » et hétérodoxe en source primaire, et la contre-évaluation de la DG Trésor

### Takeaway
- **Arguments chiffrés du camp « demande ».** Ils portent sur les multiplicateurs budgétaires, et non sur des instruments de pouvoir d'achat évalués causalement :
  - OFCE : +1 % de PIB d'investissement public financé par la dette donne +1,1 % de PIB à 3 ans ;
  - revue de littérature publiée par l'OFCE : multiplicateur moyen des dépenses publiques de 0,8.
- **France « wage-led ».** Le classement de la France comme régime de croissance tiré par les salaires (Onaran et Galanis, OIT 2012) est une estimation macro-économétrique sans chiffre France retrouvé.
- **Bilan 2017-2022, deux lectures.**
  - Trésor (RESF 2022, mesures entrées en vigueur), tel que rapporté par l'IPP : +2,2 % en moyenne et +4 % pour le premier dixième.
  - IPP (mesures décidées) : +1,9 % en moyenne, +0,8 % pour les 5 % les plus modestes, contre +3,3 % pour le 1 % le plus aisé.

### Cited Findings

**OFCE, multiplicateurs (lu)**
- **Policy brief n°7 du 30 novembre 2016** (Ragot, Saraceno et al., niveau 4).
  - +1 point de PIB d'investissement public financé par la dette donne environ +1,1 % de PIB à 3 ans et 245 000 chômeurs de moins.
  - +0,4 % seulement s'il est financé par une baisse des autres dépenses publiques.
  - Pas d'effet d'éviction de l'investissement public sur l'investissement privé en France sur données agrégées.
  - [OFCE PB 07-2016](https://www.ofce.sciences-po.fr/pdf/pbrief/2016/pbrief07.pdf)
- **Revue de littérature** (Le Garrec et Touzé, *Revue de l'OFCE* n°175, 2021, p. 5-32 ; revue narrative, pas méta-analyse formelle) : multiplicateur des dépenses publiques de 0,8 en moyenne, avec une forte variabilité ; il monte à 1,3 à 2,5 en période de crise. Lu : abstract. [Revue de l'OFCE 175 (IDEAS)](https://ideas.repec.org/a/cai/reofsp/reof_175_0005.html)

**Croissance tirée par les salaires (lu : abstract)**
- Onaran et Galanis (OIT, document de travail 2012, modèle post-keynésien) : la zone euro, l'Allemagne, la France et l'Italie sont des régimes « wage-led ». Une baisse de la part salariale y réduit la croissance.
- L'effet chiffré pour la France n'a pas été retrouvé.
- Niveau 5/4 (estimation macro-économétrique).
- [OIT WP (EconPapers)](https://econpapers.repec.org/RePEc:ilo:ilowps:994786233402676)
- **Contre-argument :** selon l'OFCE (prévisions d'avril 2026), la part des salaires dans la valeur ajoutée nette des branches marchandes a augmenté en France de 1995 à 2020 et atteint les niveaux les plus élevés d'un panel de six pays de la zone euro. L'OFCE souligne que ce résultat dépend de son concept et contraste avec le consensus d'une part salariale à peu près stable depuis la fin des années 1980. [OFCE, part des salaires dans la VA](https://www.ofce.sciences-po.fr/prev/prev2603/es/part_va/part_va.html)

**OIT, Rapport mondial sur les salaires 2024-25 (lu)**
- Salaires réels mondiaux : +1,8 % en 2023 ; +2,7 % en 2024 selon des données préliminaires des deux premiers trimestres.
- Économies avancées du G20 : −2,8 % en 2022, −0,5 % en 2023, puis +0,9 % en 2024.
- Les inégalités salariales ont baissé dans environ deux tiers des 72 pays étudiés depuis le début du siècle.
- Aucun chiffre propre à la France dans les textes lus.
- [OIT, GWR 2024-25](https://www.ilo.org/publications/flagship-reports/global-wage-report-2024-25-wage-inequality-decreasing-globally) ; [OIT, executive summary](https://www.ilo.org/sites/default/files/2024-11/GWR2024_English_ExecutiveSummary_WEB.pdf) ; [OIT, communiqué](https://www.ilo.org/resource/news/wage-inequality-decreasing-globally)

**Fiscalité du sommet de la distribution (IPP, lu)**
- Bach, Bozio, Guillouzouic et Malgouyres relient les déclarations des ménages aux comptes des sociétés qu'ils contrôlent (données fiscales 2016, niveau 5).
- Taux effectif de prélèvement : environ 46 % pour le 0,1 % le plus aisé, contre environ 26 % pour le 0,0002 % le plus aisé (45 % et 25 % dans la version 2025).
- Cause : l'impôt sur les sociétés, plus faible que l'impôt sur le revenu, est le principal impôt payé.
- [IPP, « What taxes do billionaires pay »](https://www.ipp.eu/en/publication/what-taxes-do-billionaires-pay/) ; [WP 2025](https://www.rfberlin.com/wp-content/uploads/2025/09/25070.pdf)
- C'est, à mon sens, le fondement empirique des propositions de taxe minimale sur les très hauts patrimoines (inférence). Les publications du World Inequality Lab elles-mêmes n'ont pas été consultées.

**Bilan redistributif 2017-2022 : Trésor, IPP, OFCE, INSEE (tous niveau 4, microsimulations)**
- **IPP, note n°81 (mars 2022), lu.** +1,9 % du niveau de vie en moyenne, +0,8 % pour les 5 % les plus modestes, +3,3 % pour le 1 % le plus aisé (transformation de l'ISF en IFI et prélèvement forfaitaire unique). Environ 24 % de perdants en moyenne au sein de chaque centième. L'IPP précise que ce n'est pas « l'effet total du quinquennat sur le pouvoir d'achat ». [IPP, note 81](https://www.ipp.eu/wp-content/uploads/2025/05/81_Note_IPP_81_mar2022.pdf)
- **Trésor, RESF 2022, rapporté par l'IPP (note 81).** Effet moyen de +2,2 % (contre 1,9 % pour l'IPP) et +4 % pour le premier dixième (contre +1,3 % pour l'IPP en dixièmes). Le RESF lui-même n'a pas été lu.
- **OFCE, policy brief n°104 (17 mars 2022), lu.** Mesures socio-fiscales pérennes des lois de finances 2018 à 2022, analyse statique : en euros, le bilan reste marqué par la réforme de la fiscalité du capital de 2018 ; en % du niveau de vie, presque tous les vingtièmes gagnent plus de 2 %, et les ménages du milieu de la distribution le plus. En intégrant l'emploi et les salaires, le premier dixième gagnerait plus de 600 € par unité de consommation sur le quinquennat (près de 6 %), un gain près de deux fois supérieur en % à celui du dernier dixième mais près de quatre fois inférieur en euros. [OFCE PB 104](https://www.ofce.sciences-po.fr/pdf/pbrief/2022/OFCEpbrief104.pdf)
- **INSEE, France portrait social 2023 (mesures 2022 seules), lu** : +0,7 % en moyenne ; 1er dixième +3,3 % (360 €, dont +2,6 % dus aux mesures exceptionnelles) ; dernier dixième +0,4 % (280 €). [INSEE FPS 2023](https://www.insee.fr/fr/statistiques/7666909)
- **Pourquoi les écarts.** Selon l'IPP, la différence avec le Trésor tient essentiellement au champ : mesures entrées en vigueur durant le quinquennat (Trésor) contre mesures décidées durant cette période (IPP) ; l'IPP couvre aussi l'ensemble des administrations publiques. L'OFCE se limite aux mesures pérennes dans son analyse statique.

### Inferences
- **Le camp « demande » argumente surtout par la négative** : l'austérité coûte de la croissance, avec un multiplicateur moyen de l'ordre de 0,8 (plus élevé en crise). Je n'ai trouvé aucun instrument « demande » de pouvoir d'achat évalué causalement en France, au-delà des transferts déjà chiffrés (bouclier, primes). Son levier actionnable le mieux documenté est l'investissement public financé par le déficit (+1,1 % de PIB à 3 ans selon le modèle OFCE). Le chiffre tombe à +0,4 % à budget constant, ce qui affaiblit l'argument dans un contexte de dette publique à 115,5 % du PIB en 2025 (OCDE 2026, lu).
- **Le désaccord Trésor-IPP est surtout un désaccord de périmètre, pas de faits.** L'IPP l'attribue au champ des mesures (entrées en vigueur ou décidées). Les mesures de 2022, exceptionnelles comprises, ont favorisé le bas de l'échelle en % (INSEE), et les réformes de la fiscalité du capital ont favorisé le très haut (IPP). Un OGSM devrait fixer le périmètre avant de citer l'un ou l'autre.
- **Les multiplicateurs ne sont pas des preuves causales** au sens demandé : ils viennent de modèles (niveau 4) ou de régressions macro. Le camp « offre » s'appuie aussi surtout sur des simulations (élasticités OCDE). À ce niveau d'agrégation, aucun des deux camps n'a de preuve quasi-expérimentale.

### Gaps
- Économistes atterrés : leur note sur le budget 2025 (multiplicateur de 0,7) a été retirée, la source n'étant pas blue chip.
- IRES : aucune publication primaire récupérée (recherches infructueuses).
- WIL et Piketty : pas de texte spécifique à la France consulté ; l'IPP a été utilisé à la place.
- Rapport de l'OIT 2024-25 : chiffres France non obtenus.
- RESF 2022 du Trésor : non lu en source primaire (site injoignable) ; ses chiffres viennent de la note IPP n°81.
- Effet de l'investissement public estimé par l'OFCE après 2021 : non trouvé.

---

## Q7. Lacunes comblées : revenu médian en SPA, revenu disponible ajusté, OCDE, PIAAC 2023, chiffrages de l'OCDE 2026

### Takeaway
- **Revenu médian en SPA (Eurostat).** C'est le meilleur indicateur du « vécu » en comparaison internationale. La France passe de **127 % de la médiane UE en 2015 à 105 % en 2025**. C'est un décrochage plus fort que sur la consommation individuelle effective par habitant (AIC, indice UE=100 de 120 en 2000 à 106 en 2024, provisoire ; [Eurostat prc_ppp_ind](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_ppp_ind?geo=FR&na_item=VI_PPS_EU27_2020_HAB&ppp_cat=A01&time=2000&time=2024&format=JSON&lang=EN), lu). Elle est 11e de l'UE27, juste devant Chypre et derrière Malte, la Finlande et la Suède.
- **Revenu disponible ajusté des ménages par habitant en SPA.** Il passe de 117 % de l'UE en 2014 à 106 % en 2025. En termes réels, la France ne progresse que de +5,1 % sur 2019-2025, contre +7,5 % pour l'UE.
- **Compétences (PIAAC 2023).** La France est sous la moyenne OCDE dans les trois domaines : 255 contre 260 en littératie, 257 contre 263 en numératie, 248 contre 251 en résolution adaptative de problèmes. La part d'adultes faibles en littératie monte à 28 %, contre 22 % en 2012.
- **Simulation de l'OCDE 2026.** L'ensemble des réformes recommandées rapporterait +4,5 % de PIB à 10 ans et +10,4 % à 25 ans. Les seniors y comptent pour près de la moitié à 10 ans. La concurrence (+0,5) et le numérique (+0,8) pèsent peu.

### Cited Findings

**Eurostat ilc_di03 : revenu équivalent médian en SPA (lu, API, jeu de données mis à jour le 8 décembre 2026)**
- Source : [API ilc_di03](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/ilc_di03?geo=FR&geo=DE&geo=NL&geo=BE&geo=AT&geo=IT&geo=ES&geo=DK&geo=SE&geo=IE&geo=LU&geo=EU27_2020&unit=PPS&statinfo=MED_EI&age=TOTAL&sex=T&time=2005&time=2010&time=2015&time=2019&time=2022&time=2023&time=2024&time=2025&format=JSON&lang=EN)
- Note : dans EU-SILC, la période de référence des revenus est l'année civile précédant l'enquête, pour tous les pays ([métadonnées Eurostat](https://ec.europa.eu/eurostat/cache/metadata/en/ilc_sieusilc.htm), lu).

| SPA | 2015 | 2019 | 2022 | 2023 | 2024 | 2025 | Indice UE=100 en 2015 | Indice UE=100 en 2025 |
|---|---|---|---|---|---|---|---|---|
| UE27 | 15 641 | 17 480 | 18 714 | 19 903 | 21 245 | 22 638 | 100 | 100 |
| France | 19 885 | 20 471 | 20 575 (b) | 21 875 | 23 222 | 23 792 | 127,1 | **105,1** |
| Allemagne | 20 365 | 22 693 | 23 127 | 24 086 | 25 192 | 26 594 | 130,2 | 117,5 |
| Pays-Bas | 19 387 | 21 968 | 25 437 | 25 116 | 27 091 | 29 714 | 123,9 | 131,3 |
| Belgique | 19 921 | 22 141 (b) | 24 159 | 25 150 | 26 361 | 26 860 | 127,4 | 118,7 |
| Autriche | 21 981 | 23 687 | 25 119 | 28 690 | 29 758 | 32 385 | 140,5 | 143,1 |
| Italie | 15 395 | 17 099 | 18 472 | 19 691 | 20 804 | 22 624 | 98,4 | 99,9 |
| Espagne | 14 463 | 16 171 | 17 254 | 19 021 | 20 800 | 22 408 | 92,5 | 99,0 |

- (b) = rupture de série. Indices calculés par moi à partir des niveaux de l'API.
- **Rang 2025 dans l'UE27 (SPA)** :

| Rang | Pays | SPA |
|---|---|---|
| 1 | Luxembourg | 37 673 |
| 2 | Autriche | 32 385 |
| 3 | Pays-Bas | 29 714 |
| 4 | Belgique | 26 860 |
| 5 | Allemagne | 26 594 |
| 6 | Irlande | 25 449 |
| 7 | Danemark | 25 296 |
| 8 | Suède | 24 826 |
| 9 | Finlande | 24 091 |
| 10 | Malte | 24 054 |
| **11** | **France** | **23 792** |
| 12 | Chypre | 23 782 |
| 13 | Slovénie | 22 635 |
| 14 | Italie | 22 624 |
| 15 | Espagne | 22 408 |

  Source : [API ilc_di03, tous pays 2025](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/ilc_di03?unit=PPS&statinfo=MED_EI&age=TOTAL&sex=T&time=2025&format=JSON&lang=EN)

**Eurostat tec00113 : revenu disponible brut ajusté des ménages par habitant en SPA (lu, API, mis à jour le 16 novembre 2026)**
- Niveaux 2025 (p = provisoire) : France 32 914 (p), UE27 31 029, Allemagne 39 396 (p), Pays-Bas 36 176 (p), Autriche 35 387, Belgique 34 156 (p), Italie 29 489 (p), Espagne 27 857 (p).
- Indices UE=100, calculés par moi :

| Pays | 2014 | 2019 | 2025 |
|---|---|---|---|
| France | 116,6 | 111,0 | 106,1 |
| Allemagne | 131,7 | 131,4 | 127,0 |
| Pays-Bas | 114,6 | 111,7 | 116,6 |
| Belgique | 118,6 | 112,7 | 110,1 |
| Autriche | 124,1 | 115,5 | 114,0 |

- Source : [API tec00113](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/tec00113?geo=FR&geo=DE&geo=NL&geo=BE&geo=AT&geo=IT&geo=ES&geo=DK&geo=SE&geo=EU27_2020&sinceTimePeriod=2010&format=JSON&lang=EN)
- **Revenu disponible brut réel par habitant (indice 2008 = 100), Eurostat tepsr_wc310 :**

| Pays | 2019 | 2025 | Évolution 2019-2025 |
|---|---|---|---|
| France | 106,84 | 112,34 (p) | +5,1 % |
| Allemagne | 114,61 | 119,92 (p) | +4,6 % |
| Pays-Bas | 106,40 | 114,30 (p) | +7,4 % |
| UE27 | 108,38 | 116,52 | +7,5 % |

  Source : [API tepsr_wc310](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/tepsr_wc310?geo=FR&geo=DE&geo=NL&geo=BE&geo=AT&geo=IT&geo=ES&geo=DK&geo=SE&geo=EU27_2020&sinceTimePeriod=2015&format=JSON&lang=EN)

**OCDE**
- Revenu disponible médian des ménages : **37,8 milliers USD en PPA (2023), contre 30,5 pour l'OCDE (2022)**. Gini 0,299 (2023) contre 0,316 (OCDE, dernières données disponibles). Taux de pauvreté relative 8,7 % (2023) contre 11,5 % (OCDE, 2022). Lu, tableau des statistiques de base de l'Étude France 2026. [OCDE France 2026 (PDF FR)](https://www.oecd.org/content/dam/oecd/fr/publications/reports/2026/06/oecd-economic-surveys-france-2026_9d9a60a5/65cc698e-fr.pdf)
- Le revenu disponible ajusté par habitant en PPA et le rang OCDE (tableau de bord des ménages) n'ont pas été obtenus. Le Data Explorer de l'OCDE n'a pas été interrogé ; les pages web oecd.org renvoient 403.

**PIAAC 2023 (Enquête sur les compétences des adultes, 16-65 ans), lu**
- **Scores moyens** (tableaux OCDE reproduits par l'office statistique irlandais) : France 255 en littératie, 257 en numératie, 248 en résolution adaptative de problèmes, contre des moyennes OCDE de 260, 263 et 251. La France est significativement sous la moyenne dans les trois domaines (écarts de −5, −6 et −3 points). [CSO Ireland, PIAAC 2023, comparaison internationale](https://www.cso.ie/en/releasesandpublications/ep/p-piaac/programmefortheinternationalassessmentofadultcompetenciespiaac2023/internationalcomparison)
- **Faibles compétences** : 28 % des adultes au niveau 1 ou en dessous en littératie (moyenne OCDE : 26 %), contre 22 % en 2012 (27,5 % contre 21,7 %). [CSO Ireland](https://www.cso.ie/en/releasesandpublications/ep/p-piaac/programmefortheinternationalassessmentofadultcompetenciespiaac2023/internationalcomparison) ; [LEO/Université de Hambourg, fiche France](https://leo.blogs.uni-hamburg.de/wp-content/uploads/2025/09/LEO-PIAAC-2023-Brochure_CountryStoryTable_France-v3.pdf)
- **Lien compétences → productivité et salaires (niveau 5, observationnel).**
  - Andrews, Égert et de la Maisonneuve (2025, OCDE WP 1834) : la productivité sectorielle est liée aux compétences moyennes des adultes, en partie via un lien entre compétences et intensité de R&D, qui expliquerait environ un quart des écarts de productivité sectorielle entre pays ; l'allocation des compétences entre postes et entreprises en explique au moins 12 %. Lu : abstract. [IDEAS](https://ideas.repec.org/p/oec/ecoaaa/1834-en.html) ; [CSLS](https://csls.ca/ipm-archive/ipm-issue-49/adult-skills-and-productivity-new-evidence-from-piaac-2023/)
  - Simulation OCDE 2026 : +9 % de score PIAAC d'ici 2050 donne +0,3 % de PIB à 10 ans et +1,4 % à 25 ans (lu).
  - Aucun rendement salarial des compétences propre à la France n'a été trouvé.

**Étude économique de l'OCDE, France 2026, tableau 1.7 (niveau 4, lu)**
- Méthode : « relations observées par le passé entre réformes et taux de croissance dans les pays de l'OCDE », sous hypothèse de mise en œuvre rapide et complète.
- Effets cumulés sur le niveau de PIB :

| Réforme | Scénario | 10 ans | 25 ans |
|---|---|---|---|
| Incitations à la R&D | +0,5 point de dépense de R&D | 0,1 | 0,8 |
| Réglementation des services | PMR ramené à la moyenne OCDE en 5 ans | 0,5 | 0,7 |
| Numérique et IA | Adoption accrue | 0,8 | 1,1 |
| Retraites et seniors | Emploi des 55-74 ans à la moyenne OCDE d'ici 2050 | 2,0 | 4,5 |
| Jeunes | Emploi des 15-24 ans à la moyenne OCDE d'ici 2050 | 0,8 | 1,7 |
| Éducation et formation | +9 % de score PIAAC d'ici 2050 | 0,3 | 1,4 |
| **Total** | | **4,5** | **10,4** |

- Le texte du rapport annonce +4,6 % et +10,5 %, contre 4,5 et 10,4 dans le tableau (arrondi).
- [OCDE France 2026 (PDF FR)](https://www.oecd.org/content/dam/oecd/fr/publications/reports/2026/06/oecd-economic-surveys-france-2026_9d9a60a5/65cc698e-fr.pdf)

### Inferences
- **Le décrochage relatif est plus fort sur la médiane que sur la moyenne.** En AIC (agrégat), la France perd 14 points d'indice en 24 ans (2000-2024). Sur le revenu médian en SPA, elle en perd 22 en dix ans (2015-2025). Lectures possibles :
  - le ménage médian français a moins profité de la croissance que l'agrégat ;
  - les pays d'Europe centrale et orientale, qui convergent, tirent la médiane UE plus vite que la moyenne ;
  - la rupture de série française de 2022 joue.

  À vérifier avant d'en faire un message principal (inférence). L'Espagne et l'Italie se sont fortement rapprochées de la France (99-100 contre 105).
- **Écarts de mesure.** Le revenu médian OCDE en PPA (37,8 contre 30,5) place la France au-dessus de la moyenne OCDE, et l'indicateur Eurostat la place à 105 % de l'UE. Les deux ne sont pas contradictoires : la moyenne OCDE inclut des pays plus pauvres (Mexique, Turquie, Colombie). Pour un objectif « relativité internationale », comparer à un panel fixe de pairs (Allemagne, Pays-Bas, Belgique, Autriche) évite l'effet de composition.
- **Tableau OCDE 2026.** Il confirme la hiérarchie des notes précédentes : l'emploi (hors périmètre) domine. Parmi les leviers de ce périmètre, numérique (+0,8) > réglementation des services (+0,5) > éducation (+0,3) > R&D (+0,1) à 10 ans. Ce sont des simulations fondées sur des élasticités transnationales (niveau 4), pas des effets mesurés en France.

### Gaps
- Revenu disponible ajusté OCDE par habitant en PPA et rang de la France : non obtenus.
- Scores PIAAC : les pages OCDE et DEPP renvoient 403 ; les scores viennent des tableaux OCDE reproduits par le CSO irlandais. La part des 25-64 ans faibles en littératie et l'écart de la France à la moyenne en 2012 n'ont pas pu être lus et ont été retirés.
- Rendement salarial des compétences PIAAC pour la France : non trouvé.
- Rupture de série 2022 de l'enquête EU-SILC France : son effet sur la tendance médiane n'a pas été documenté (métadonnées non lues).
