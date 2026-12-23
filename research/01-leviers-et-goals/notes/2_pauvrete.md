> **Archive de travail.** Cette note cite encore des sources retirées le 23 décembre 2026 (non lues, ou revues de second rang lues en résumé). Liste : `research/data/retraits.jsonl`. Ne pas citer cette note : utiliser `research/03-pauvrete/` et `research/data/`.

# Reducing the share of the French population below the poverty line ("réduction du taux de la population en dessous du seuil de pauvreté") — indicators, targets, levers, disagreements

Research date: 14 Dec 2026. Eurostat values were pulled directly from the Eurostat dissemination API on that date (base URL: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/{dataset}). EU-SILC "year N" in Eurostat tables uses income of year N-1: "the reference period of income refers to the calendar year before the year in which the survey took place" ([Eurostat, Information on data](https://ec.europa.eu/eurostat/web/income-and-living-conditions/information-data), lu). So **SILC 2025 ≈ income 2024 ≈ ERFS 2024**.

Verification status: every claim below was checked against the source it cites on 14 Dec 2026 (status `lu` unless stated otherwise).

---

## 1. How the objective is measured and where France stands (indicators, latest values, trend, EU comparison, measurement debates)

### Takeaway
On the national headline (INSEE ERFS, 60% of median), France is at **15.4% in 2024 (9.8 million people), flat on 2023 and the highest since the series starts in 1996**. Most other indicators point the same way: the 50% rate, child poverty, AROPE and anchored poverty are all up since 2019. Two do not: severe material and social deprivation is slightly down (7.3% → 7.0%, Eurostat) and INSEE's poverty intensity is roughly flat (20.0% in 2019, 19.7% in 2024). Among the clearer facts: France's EU-SILC poverty rate went from clearly below the EU average (13.6% vs 17.4% in 2015) to **equal to it (16.3% vs 16.3%) in 2025**. Its poverty rate anchored on 2008 rose while the EU's fell. So the deterioration is not just a mechanical effect of a relative threshold.

### Cited Findings

**National headline: INSEE ERFS (France métropolitaine, ordinary housing)**
- 2024: poverty rate (60% of median) **15.4%**, the same as 2023 and the highest since 1996. **9,817,000 poor** (9,792,000 in 2023). The threshold is **€1,337/month per UC**. Intensity is **19.7%** (+0.5 pt), and the median living standard of the poor is €1,074/month — [INSEE Première n°2117, "Niveau de vie et pauvreté en 2024" (July 2026)](https://insee.fr/fr/statistiques/9019316)
- Trajectory: 14.4% (2022) → 15.4% (2023) → 15.4% (2024). The 2023 rise is linked to a fall, after inflation, in the living standard of the bottom 30%. For families it is also linked to the non-renewal in 2023 of the exceptional 2022 aids. — [INSEE IP 2117](https://insee.fr/fr/statistiques/9019316)
- The 2024 stability is a relative-threshold effect. D1 rose +1.7% and D2 +2.1% in real terms, about as fast as the median (+1.8%). **With the threshold held constant in 2023 euros, the 2024 poverty rate would have fallen 0.8 pt.** — [INSEE IP 2117](https://insee.fr/fr/statistiques/9019316)
- Groups, 2024:
  - Children: **22.4%** (+0.5 pt after +1.3 pt in 2023).
  - Single-parent families: **34.0%** (+2.2 pts between 2022 and 2024).
  - Retirees: 10.4%. Unemployed: 36.1%. Other inactive: 37.6%. Self-employed: 18.4%. Salaried: 6.9% (+0.3 pt).
  - Source: [INSEE IP 2117](https://insee.fr/fr/statistiques/9019316)
- Inequality, 2024:
  - Gini **0.302**, the highest since 1996. D9/D1 3.48. S80/S20 4.6.
  - Median living standard €26,740/yr (€2,228/month).
  - Inflation: +2.0% in 2024, +4.9% in 2023, +5.2% in 2022.
  - Source: [INSEE IP 2117](https://insee.fr/fr/statistiques/9019316)
- Methodological breaks: the series has breaks in **2010, 2012 and 2020**. INSEE chains the series back to 1996 at constant methodology. The 2020 data are fragile, and pre-2020 values in the online annual series differ from the rétropolées values in the IP. — [INSEE IP 2117](https://insee.fr/fr/statistiques/9019316); [INSEE series 1975-2024](https://www.insee.fr/fr/statistiques/2408282)
- Scope: the headline covers **63.8 M people** in metropolitan France, ordinary housing only. It excludes the DROM, people in institutions and homeless people. A wider-scope INSEE estimate gives **11.2 million poor in 2021**. — [INSEE IP 2117](https://insee.fr/fr/statistiques/9019316)
- The 50% threshold rate is not given in the IP text. INSEE's series "[Taux de pauvreté selon le seuil, 1975-2024](https://www.insee.fr/fr/statistiques/2408282)" gives **8.8% in 2024** (8.4% in 2023, 7.5% in 2020) at 50%, and 4.5% in 2024 at 40%. Values before 2020 in that series are not the retropolated ones used in the IP.

**EU comparison: Eurostat EU-SILC (pulled from API, 14 Dec 2026)**

AROP at 60% of median (ilc_li02), total population:

| | 2015 | 2019 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|
| France | 13.6 | 13.6 | 15.6 | 15.4 | 15.9 | **16.3** |
| EU-27 | 17.4 | 16.5 | 16.5 | 16.2 | 16.2 | **16.3** |

— [Eurostat ilc_li02](https://ec.europa.eu/eurostat/databrowser/view/ilc_li02/default/table)

AROP at 50% of median (ilc_li02):

| | 2015 | 2019 | 2025 |
|---|---|---|---|
| France | 6.5 | 6.7 | **9.4** |
| EU-27 | 11.0 | 10.2 | **9.9** |

France's rate at 40% of median went from 2.8 (2015) to **4.8 (2025)**, against EU 6.5 → 5.3. **France's deep poverty is rising**: since 2015 the 50% rate is up 2.9 pts (more than the 60% rate, +2.7) and the 40% rate +2.0 pts (less in points, but +71% in relative terms). — [Eurostat ilc_li02](https://ec.europa.eu/eurostat/databrowser/view/ilc_li02/default/table)

- Child AROP (<18, 60%): France 18.7 (2015) → 22.8 (2025). EU 2025: 19.6. — [Eurostat ilc_li02](https://ec.europa.eu/eurostat/databrowser/view/ilc_li02/default/table)
- **AROPE** (EU 2030 headline, ilc_peps01n):
  - France 18.8% (2019) → **20.8% (2025)**, i.e. **11.716 M → 13.863 M people (+2.15 M vs 2019)**. EU-27: 21.1% → 20.9% (92.2 M → 92.7 M).
  - Children <18 AROPE: France 24.1% (2019) → **27.5% (2025)**, against EU 24.3%.
  - Source: [Eurostat ilc_peps01n](https://ec.europa.eu/eurostat/databrowser/view/ilc_peps01n/default/table)
- AROPE 2025 ranking: CZ 11.5, PL 15.0, SI 15.5, NL 15.8, NO 16.1, BE 16.5, SK 16.7, CY 17.1, FI 17.2, DK 17.9 … **FR 20.8**, EU 20.9, DE 21.2, IT 22.6, ES 25.7, BG 29.0. For children, France (27.5) is the fifth-worst EU state, better only than ES 33.8, BG 33.1, RO 32.4 and EL 29.6; Italy (27.1) is slightly better than France. — [Eurostat ilc_peps01n](https://ec.europa.eu/eurostat/databrowser/view/ilc_peps01n/default/table)
- AROP 60% 2025 best in class: CZ 9.6, BE 10.9, NO 11.3, DK 11.8, SK 12.2, IE 13.0, PL 13.2, FI 13.4, NL 13.4 … FR 16.3 (rank about 17th out of 27). At 50%: CZ 4.8, BE 5.1, NO 5.8, IE 6.4, NL 6.5 … FR 9.4. — [Eurostat ilc_li02](https://ec.europa.eu/eurostat/databrowser/view/ilc_li02/default/table)
- **AROP anchored at 2008** (ilc_li22b): France 13.0 (2015) → 12.1 (2019) → **15.6 (2025)**, against EU 18.5 → 14.1 → **11.8**. — [Eurostat ilc_li22b](https://ec.europa.eu/eurostat/databrowser/view/ilc_li22b/default/table)
- **Severe material and social deprivation** (ilc_mdsd11): France 7.3 (2019) → **7.0 (2025)**, against EU 6.7 → 6.3. — [Eurostat ilc_mdsd11](https://ec.europa.eu/eurostat/databrowser/view/ilc_mdsd11/default/table)
- Material and social deprivation, national: **13% of the population (8.6 M) in 2024**, 0.6 pt above the 2013-2020 average. Heating-related deprivation has doubled since 2014, and food-related deprivation is up 30%. — [CNLE note de cadrage, June 2026](https://solidarites.gouv.fr/sites/solidarite/files/2026-06/note-de-cadrage-trajectoire-de-baisse-de-la-pauvret%C3%A9-CNLE-juin-2026.pdf)
- **Persistent AROP** (60%, ilc_li21): France 8.0 (2019) → 7.1 (2023) → 10.4 (2024) → **10.3 (2025)**, against EU 9.8 (2025). — [Eurostat ilc_li21](https://ec.europa.eu/eurostat/databrowser/view/ilc_li21/default/table). The 2023→2024 jump of +3.3 pts looks like a panel or sample artefact. Treat with caution.
- AROP before social transfers (pensions counted as primary income, ilc_li10): France 26.5% (2025) → 16.3% after, against EU 24.4% → 16.3%. France's transfer system reduces the AROP by **~10.2 pts vs ~8.1 pts for the EU** in this Eurostat definition. — [Eurostat ilc_li10](https://ec.europa.eu/eurostat/databrowser/view/ilc_li10/default/table)
- Overseas: Guyane has the highest regional AROP in the EU, **53.3% (2024)**. — [Eurostat news, 24 Nov 2025](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20251124-1)
- "Grande pauvreté" (income <50% of median AND severe deprivation, 7 of 13 items): **2 million people in 2018**. One third were children, and 24% lived in the DROM (10% at Mayotte). — [France Stratégie, comité d'évaluation, Rapport 2022](https://solidarites.gouv.fr/sites/solidarite/files/2023-06/fs-2022-rapport-pauvrete-juillet_0.pdf)

**Measurement debates**
- **Relative vs absolute or anchored.** A relative threshold moves with the median, so measures that raise middle incomes raise the poverty rate. INSEE/DREES estimate that 2019 measures outside the strategy added **+0.5 pt** to poverty. Of this, +0.2 pt came from freezes and under-indexation of benefits (pensions not evaluated). The rest came mainly from overtime exemptions, the CSG cut for retirees and the taxe d'habitation cut, which raised the median and therefore the threshold. — [France Stratégie Rapport 2022, p.33](https://solidarites.gouv.fr/sites/solidarite/files/2023-06/fs-2022-rapport-pauvrete-juillet_0.pdf)
- INSEE's constant-threshold variant shows −0.8 pt in 2024 where the relative rate shows 0. — [INSEE IP 2117](https://insee.fr/fr/statistiques/9019316)
- The anchored-2008 Eurostat measure nonetheless shows France worsening (12.1 → 15.6, 2019-2025) while the EU improved. — [Eurostat ilc_li22b](https://ec.europa.eu/eurostat/databrowser/view/ilc_li22b/default/table)
- **Beyond the monetary rate.** CNLE asks that targets go beyond the relative monetary rate to include **intensity** and the **eradication of grande pauvreté**, plus deprivation and subjective measures. — [CNLE note de cadrage, June 2026](https://solidarites.gouv.fr/sites/solidarite/files/2026-06/note-de-cadrage-trajectoire-de-baisse-de-la-pauvret%C3%A9-CNLE-juin-2026.pdf)
- **Equivalence scale.** The Sénat's Délégation aux droits des femmes recommends revising the equivalence scales "afin de mieux appréhender le coût de l'enfant et le surcoût de la monoparentalité" (recommendation 1). — [Sénat, recommandations familles monoparentales](https://www.senat.fr/fileadmin/Office_et_delegations/Droits_des_femmes/Controle/Reco_FM.pdf)

### Inferences
- **Choice of KPI is not neutral, and the candidates disagree in magnitude, not direction.**
  - ERFS 60%: 15.4%. It is the national headline, but it excludes the DROM and homeless people and comes with a ~18-month lag (2024 data published July 2026).
  - EU-SILC 60%: 16.3%. Comparable across the EU.
  - AROPE: 20.8%. This is the EU 2030 target metric.
  - Anchored poverty is immune to "median-raising" artefacts.
  - Intensity and the 50% rate capture depth.
  - Since 2019 the rates (60%, 50%, AROPE, anchored) have all deteriorated, so the diagnosis is robust to the choice of rate. Intensity (INSEE 20.0% → 19.7%) and severe deprivation (Eurostat 7.3% → 7.0%) have not.
- The 50% rate rose more than the 60% rate in points, and the 40% rate rose most in relative terms. The deterioration is concentrated toward the bottom, consistent with RSA and APL erosion (section 3), not just a near-threshold churn.
- Second-order trap for an OGSM goal: a target on the relative rate can be hit or missed through middle-class tax measures, not just anti-poverty spending. A robust scorecard should pair the relative rate with an anchored or constant-threshold rate and with intensity.

### Gaps
- INSEE ERFS persistent-poverty series: not found.
- AROPE broken down by its three components for France 2025 (low work intensity share): not extracted.
- Official INSEE note on the size of the 2020 break: not read.

---

## 2. Existing official targets (EU 2030 / Pillar of Social Rights, Stratégie 2018, Pacte des solidarités 2023, SDG 1, French law)

### Takeaway
France has a 2030 commitment, stated as **−1.1 million people, of whom −300,000 children**, against a 2019 baseline. Sources disagree on whether this is counted in AROPE or monetary-poverty terms. On either measure France is moving in the wrong direction (AROPE +2.15 M vs 2019). A **legal obligation (CASF art. L115-4-1) to set a quantified 5-year poverty target has never been applied**. In July 2025 the PM mandated CNLE to propose a 10-year "volontaire, chiffrée et crédible" trajectory, still in progress in 2026.

### Cited Findings
- EU: Porto 2021 / Pillar Action Plan target of **−15 M AROPE by 2030 vs 2019, including −5 M children**. — [CNLE avis Nov 2024](https://solidarites.gouv.fr/sites/solidarite/files/2024-12/Avis-CNLE-PSMT-2025-11-2024.pdf); [CNLE note de cadrage June 2026](https://solidarites.gouv.fr/sites/solidarite/files/2026-06/note-de-cadrage-trajectoire-de-baisse-de-la-pauvret%C3%A9-CNLE-juin-2026.pdf)
- EU progress: about **−2.7 M** vs 2019, with a **~12.3 M** gap remaining. — [EC, Social Protection Committee annual report 2025](https://employment-social-affairs.ec.europa.eu/news/2025-social-protection-committee-annual-report-published-2025-11-21_en)
- Eurostat data: EU AROPE 92.2 M (2019) → 92.7 M (2025), i.e. **no net reduction in the SILC-2025 vintage**. — [Eurostat ilc_peps01n](https://ec.europa.eu/eurostat/databrowser/view/ilc_peps01n/default/table). This conflicts with the SPC figure of −2.7 M, probably because of different vintages or baselines (SILC 2019 vs income year). Not resolved.
- Combined national targets sum to −15.6 M, not counting Germany and Denmark, "which do not use the AROPE indicator". — [EC press release, June 2022 (EC Representation in Cyprus copy; the DG EMPL page returned 403)](https://cyprus.representation.ec.europa.eu/news/commission-welcomes-member-states-targets-more-social-europe-2030-2022-06-16_en)
- **France's contribution: −1.1 M people, including −300,000 children, by end-2030.** The official French report quotes the minister's letter of 15 June 2022 to the Commission: "la France s'engage à ce que, d'ici fin 2030, 1,1 million de personnes (dont 300 000 enfants) sortent de la pauvreté". The letter as quoted names no indicator or baseline. — [DGCS, Rapport national de mise en œuvre de la garantie européenne pour l'enfance 2022-2023 (March 2024)](https://ec.europa.eu/social/BlobServlet?docId=27885&langId=en)
- CNLE describes the same target as a fall in people below the *monetary* poverty line vs 2019. — [CNLE avis Nov 2024](https://solidarites.gouv.fr/sites/solidarite/files/2024-12/Avis-CNLE-PSMT-2025-11-2024.pdf)
- CNLE's 2026 note frames it differently: a cut of 1.1 M in "personnes pauvres". From 9.1 M in 2021 that would mean 8 M by 2030, i.e. **−1.8 M vs 9.8 M in 2023**. — [CNLE note de cadrage June 2026, §10](https://solidarites.gouv.fr/sites/solidarite/files/2026-06/note-de-cadrage-trajectoire-de-baisse-de-la-pauvret%C3%A9-CNLE-juin-2026.pdf)
- **Disagreement on the baseline and indicator:** 2019 (CNLE 2024) vs 2021 (CNLE 2026); AROPE (EU framework) vs monetary poverty (CNLE). The ministerial letter quoted by DGCS does not settle it. Inference: since the Commission's −15.6 M sum excludes only Germany and Denmark as non-AROPE, France's −1.1 M is counted in AROPE terms at EU level.
- **SDG 1.** CNLE states France "a entrepris de réduire de moitié le taux de pauvreté monétaire national d'ici 2030". It computes a target of **7.25%** (half of 14.5% in 2021). — [CNLE note de cadrage June 2026](https://solidarites.gouv.fr/sites/solidarite/files/2026-06/note-de-cadrage-trajectoire-de-baisse-de-la-pauvret%C3%A9-CNLE-juin-2026.pdf)
  - Caveat: SDG target 1.2 reads "By 2030, reduce at least by half the proportion of men, women and children of all ages living in poverty" in all its dimensions according to national definitions ([UN SDG Goal 1](https://sdgs.un.org/goals/goal1)). It is a global target. No legislated French rate target exists: the quantified target required by CASF L115-4-1 has never been set (CNLE, below). Eurostat paraphrases SDG 1 as poverty "in all its dimensions to be halved by 2030" ([Eurostat SDG 1 page](https://ec.europa.eu/eurostat/statistics-explained/index.php/SDG_1_-_No_poverty)).
- **French law:** CASF art. L115-4-1 requires the Government to define a quantified poverty-reduction objective every 5 years, with an annual report to Parliament. **Neither the Stratégie 2018-2022 nor the Pacte des solidarités referred to it.** — [CNLE note de cadrage June 2026, §11-12](https://solidarites.gouv.fr/sites/solidarite/files/2026-06/note-de-cadrage-trajectoire-de-baisse-de-la-pauvret%C3%A9-CNLE-juin-2026.pdf)
- **CNLE mandate:** announced by PM Bayrou on 3 July 2025, with a mission letter on 13 Aug 2025. It was reiterated by the following government (minister Jean-Pierre Farandou, early 2026). The task is a 10-year trajectory with intermediate steps, the means to reach it and evaluation methods. CNLE also intends to identify funding resources. — [CNLE note de cadrage June 2026](https://solidarites.gouv.fr/sites/solidarite/files/2026-06/note-de-cadrage-trajectoire-de-baisse-de-la-pauvret%C3%A9-CNLE-juin-2026.pdf)
- **Stratégie nationale 2018-2022:** 35 measures, "investissement social" and early childhood. Evaluated by a France Stratégie committee chaired by Louis Schweitzer; the report used here is from July 2022. **The only measure whose effect on the global poverty rate could be measured was the 2019 prime d'activité increase.** — [France Stratégie Rapport 2022](https://solidarites.gouv.fr/sites/solidarite/files/2023-06/fs-2022-rapport-pauvrete-juillet_0.pdf)
- **Pacte des solidarités:** 4 axes, 25 national measures. The DIPLP published a progress review in May 2025 ("Un an après", based on 2024 data). All local contracts get a mid-term evaluation in 2026. — [DIPLP, Bilan du Pacte des solidarités (copy hosted by Banque des Territoires)](https://www.banquedesterritoires.fr/sites/default/files/2025-07/Bilan%20du%20Pacte%20des%20solidarit%C3%A9s.pdf)
  - Dates: DGCS calls it the "Pacte des solidarités 2023-2027", in force from 1 January 2024 ([DGCS Child Guarantee report](https://ec.europa.eu/social/BlobServlet?docId=27885&langId=en)). CNLE dates it "2022-2027". The operational period starts in 2024.

### Inferences
- Gap to target:
  - On AROPE, France is about **+2.15 M vs 2019** against a −1.1 M commitment. That is a 3.25 M swing to close by 2030 (~5% of the population).
  - On ERFS monetary poverty, France is about **+0.9 M vs 2019** on INSEE's retropolated series (8.921 M in 2019 → 9.817 M in 2024, [INSEE IP 2117, figure 3](https://insee.fr/fr/statistiques/9019316)). CNLE counts +1.024 M between 2019 and 2023 ([CNLE avis Nov 2024](https://solidarites.gouv.fr/sites/solidarite/files/2024-12/Avis-CNLE-PSMT-2025-11-2024.pdf)); the difference is not explained in what I read.
  - Either way the 2030 target is out of reach without a major policy shift. This is a credible "goal" for an OGSM only if the indicator and baseline are fixed explicitly.
- The never-applied legal 5-year target (L115-4-1) is a ready-made governance hook: an OGSM goal could be anchored on it rather than invented.

### Gaps
- Indicator and baseline of France's 2030 national target in an EU primary document: the ministerial letter (quoted by DGCS) names neither. Council annex ST-14329-2024-ADD-3 is likely to contain it; not opened.
- Pacte des solidarités budget and measure-level evaluations: not retrieved.
- France Stratégie has not published a Pacte evaluation that I could find.
- 2019 count of poor people: 8.921 M on INSEE's retropolated series (IP 2117); France Stratégie, using the pre-retropolation INSEE figure, gives 9.2 M. Use the retropolated value for comparisons with 2024.

---

## 3. Levers: evidence, estimated impact on the poverty rate, cost, strength of evidence

### Takeaway
The best-quantified levers are monetary and static:
- Benefits and taxes together cut the poverty rate by **6.9 pts in 2022** (21.3% → 14.4%).
- Minima sociaux and family benefits each account for about −1.7 pt, the prime d'activité −1.4 pt and housing benefits −1.1 pt.
- The 2019 prime d'activité boost (+€3.9 bn) cut poverty by 0.6-0.7 pt.
- **Full take-up of RSA + prime d'activité would cut it by 0.7 pt.** Non-take-up is 33-37% for the RSA and 48-52% for the prime d'activité.

Employment-side levers (activation, TZCLD, SMIC) have weak or no measured poverty-rate effect in France. Early-childhood investment has strong long-run returns abroad but no measurable short-run poverty effect. The redistribution system's poverty-reducing power is **eroding through under-indexation** (RSA and APL against the median and rents).

### Cited Findings

**3.1 Social transfers overall: DREES "avant/après redistribution" (Ines/ERFS 2022, static)**

Effect of each step on the poverty rate, 2022 (DREES order of decomposition):

| Step | Poverty rate after step | Effect |
|---|---|---|
| Initial income (after pensions and unemployment benefits) | 21.3% | — |
| Direct taxes | 20.6% | −0.7 pt |
| Family benefits | 19.0% | −1.7 pt |
| Housing allowances | 17.9% | −1.1 pt |
| Minima sociaux (RSA, AAH, minimum vieillesse) | 16.2% | −1.7 pt |
| CEJ/Garantie jeunes | 16.1% | −0.1 pt |
| Prime d'activité | 14.7% | −1.4 pt |
| Exceptional inflation aids | 14.4% | −0.3 pt |
| **Total** | **14.4%** | **−6.9 pts** |

Intensity falls from 38.0% to 19.3% (−18.7 pts). — [DREES, Minima sociaux et prestations de solidarité, éd. 2025, fiche 03](https://drees.solidarites-sante.gouv.fr/sites/default/files/2025-12/MS2025%20-%20Fiche%2003%20-%20Les%20effets%20des%20transferts%20sociaux%20et%20fiscaux%20sur%20la%20r%C3%A9duction%20de%20la%20pauvret%C3%A9%20mon%C3%A9taire.pdf)

- Order matters: taxes placed after benefits = −2.0 pt instead of −0.7 pt. The hierarchy among benefits holds. The analysis is static, with no behavioural response. — [DREES fiche 03](https://drees.solidarites-sante.gouv.fr/sites/default/files/2025-12/MS2025%20-%20Fiche%2003%20-%20Les%20effets%20des%20transferts%20sociaux%20et%20fiscaux%20sur%20la%20r%C3%A9duction%20de%20la%20pauvret%C3%A9%20mon%C3%A9taire.pdf)
- On intensity, the prime d'activité has little effect (−0.8 pt) against family benefits −7.0, housing −5.1 and minima −6.0. It targets the modest rather than the poorest: only 19% of its spending goes to the bottom decile (pre-transfer), against 65% for minima and 57% for housing allowances. — [DREES fiche 03](https://drees.solidarites-sante.gouv.fr/sites/default/files/2025-12/MS2025%20-%20Fiche%2003%20-%20Les%20effets%20des%20transferts%20sociaux%20et%20fiscaux%20sur%20la%20r%C3%A9duction%20de%20la%20pauvret%C3%A9%20mon%C3%A9taire.pdf)
- Spending, 2022, ordinary households: housing allowances **€12.3 bn**, minima sociaux **€20.3 bn**, prime d'activité **€8.7 bn**. — [DREES fiche 03, note 10](https://drees.solidarites-sante.gouv.fr/sites/default/files/2025-12/MS2025%20-%20Fiche%2003%20-%20Les%20effets%20des%20transferts%20sociaux%20et%20fiscaux%20sur%20la%20r%C3%A9duction%20de%20la%20pauvret%C3%A9%20mon%C3%A9taire.pdf)
- Redistribution effect by household type (before → after):
  - Single parent with ≥2 children, at least one minor: 63.6% → 41.2% (−22.4).
  - Couple with ≥4 children: 62.1% → 39.8%.
  - Under-20s: 31.7% → 20.5%.
  - Single people: 25.0% → 19.2% (only −23% relative).
  - Source: [DREES fiche 03, tableau 2a](https://drees.solidarites-sante.gouv.fr/sites/default/files/2025-12/MS2025%20-%20Fiche%2003%20-%20Les%20effets%20des%20transferts%20sociaux%20et%20fiscaux%20sur%20la%20r%C3%A9duction%20de%20la%20pauvret%C3%A9%20mon%C3%A9taire.pdf)
- Non-contributive benefits are **37%** of poor households' disposable income: minima 14%, housing 10%, family 10%, prime d'activité 3%. A single private-sector tenant with no earnings got **€873/month of benefits in Jan 2025** (RSA €572 + housing allowances €301). — [DREES MS 2025](https://drees.solidarites-sante.gouv.fr/publications-communique-de-presse-documents-de-reference/panoramas-de-la-drees/251204-minima-sociaux)
- **Erosion of redistribution.** The system lifted the equivalent of **7.5 pts of the population above the threshold in 2008, but only 6 pts in 2023**. CNLE attributes this to targeting and indexation failing to follow the threshold. — [CNLE note de cadrage June 2026, §19](https://solidarites.gouv.fr/sites/solidarite/files/2026-06/note-de-cadrage-trajectoire-de-baisse-de-la-pauvret%C3%A9-CNLE-juin-2026.pdf). The definition differs from DREES's −6.9 pts in 2022, which includes taxes; the two figures are not strictly comparable.
- Indexation evidence: freezes and under-indexation in 2019 added **+0.2 pt** to poverty. — [France Stratégie Rapport 2022](https://solidarites.gouv.fr/sites/solidarite/files/2023-06/fs-2022-rapport-pauvrete-juillet_0.pdf)
- **COVID 2020:** emergency aids (80% to the bottom 3 deciles) avoided about **+0.5 pt** of poverty. — [France Stratégie Rapport 2022](https://solidarites.gouv.fr/sites/solidarite/files/2023-06/fs-2022-rapport-pauvrete-juillet_0.pdf)
- **2024 revalorisations:** RSA, AAH, prime d'activité, housing allowances and family allowances +4.6% (1 Apr 2024); basic pensions and ASPA +5.3% (1 Jan 2024). — [INSEE IP 2117](https://insee.fr/fr/statistiques/9019316)
- Strength of evidence: **high** for the static accounting (administrative + fiscal microdata, Ines microsimulation). It is **silent on behavioural or second-round effects**.

**3.2 RSA level**
- The RSA rose +43% since 2005, against +55% for the net SMIC and +50% for the median. In 2023 it was €635/month for a single person, against a net SMIC above €1,430. CNLE: this erosion "renchérit le coût de l'éradication de la pauvreté". — [CNLE note de cadrage June 2026, §20](https://solidarites.gouv.fr/sites/solidarite/files/2026-06/note-de-cadrage-trajectoire-de-baisse-de-la-pauvret%C3%A9-CNLE-juin-2026.pdf)
- 1.84 M households receive the RSA. — same source.
- Planned "Allocation sociale unifiée" (ASU) would merge RSA, prime d'activité and housing allowances. CNLE warns it must make the reduction of poverty and its intensity a major goal and avoid redistributing only among poor and modest households. — same source.

**3.3 Prime d'activité (in-work benefit)**
- The 2019 increase (up to +€90 for people earning around the SMIC; spending +€4.1 bn between 2018 and 2019, of which **€3.9 bn** due to the reform) cut the poverty rate by **0.7 pt (INSEE) / 0.6 pt (DREES-CNAF)**. INSEE: it was the 2019 measure with the largest impact on poverty and inequality. Other 2019 measures offset more than two-thirds of the gain. — [France Stratégie Rapport 2022, synthèse + p.33](https://solidarites.gouv.fr/sites/solidarite/files/2023-06/fs-2022-rapport-pauvrete-juillet_0.pdf)
- About 4.8 M households received it at end-2024. — [DREES ER 1379, July 2026](https://www.drees.solidarites-sante.gouv.fr/sites/default/files/2026-07/ER1379_Non-recours_PA.pdf)
- Strength: high (microsimulation on ERFS + CAF data). Static. IPP was commissioned to estimate indirect employment effects; result not found.

**3.4 Take-up (non-recours, "solidarité à la source")**
- **RSA, Q4 2021: non-take-up 33-37%.**
  - 1.51 M eligible households, 940k claimants, **560k non-claimants (~1 M people)**.
  - Non-claimants are more often owners, graduates and in work, and less poor before the RSA.
  - Full RSA take-up: 345k poor households would gain on average **€280/month**, and **58,000 households would leave poverty**, more than half of them single-parent families.
  - Source: [DREES Études et Résultats n°1370, May 2026](https://drees.solidarites-sante.gouv.fr/publications-communique-de-presse/etudes-et-resultats/260506-non-recours-au-rsa-fin-2021)
  - 2018 estimate: 34% on average per quarter (20% persistently, over three consecutive quarters). — [DREES Dossier 92 (2022)](https://drees.solidarites-sante.gouv.fr/sites/default/files/2022-02/DD92.pdf)
- **Prime d'activité, Q4 2021: non-take-up 48-52%.**
  - 3.4 M eligible households (6.9 M people) do not claim. Non-take-up is concentrated on small entitlements: one in three non-claimants is eligible for less than €50/UC per month.
  - Full take-up: 500k poor households gain €130/month, and **135k leave poverty = −0.5 pt**.
  - **Full take-up of RSA + prime d'activité = −0.7 pt on the poverty rate.**
  - Source: [DREES ER 1379, July 2026](https://www.drees.solidarites-sante.gouv.fr/sites/default/files/2026-07/ER1379_Non-recours_PA.pdf)
- Non-take-up elsewhere (CNLE compilation):
  - RSA about 34%, roughly 600k households and **about €3 bn not paid** per year.
  - Unemployment insurance about 30% (533k people).
  - Minimum vieillesse (single people) about 50%.
  - Complémentaire santé solidaire about 47%.
  - AME 49%.
  - Source: [CNLE note de cadrage June 2026, §25](https://solidarites.gouv.fr/sites/solidarite/files/2026-06/note-de-cadrage-trajectoire-de-baisse-de-la-pauvret%C3%A9-CNLE-juin-2026.pdf)
- **Solidarité à la source:** pre-fills quarterly RSA and prime d'activité resource declarations from administrative income data (the DRM). It was generalised for CAF recipients on 1 March 2025 and concerns more than 6 M people (4.5 M prime d'activité, 1.7 M RSA). — [Ministère des Solidarités](https://solidarites.gouv.fr/index%2Ephp/solidarite-la-source-une-reforme-cle-pour-lacces-aux-droits); [Sénat rapport r22-836](https://www.senat.fr/rap/r22-836/r22-8363.html)
  - Risk of automation errors is flagged: the Sénat estimates that about 2% of the DSN carried by the DRM contain an error. It recommends safeguards such as letting recipients correct data before payment. — [Sénat rapport r22-836](https://www.senat.fr/rap/r22-836/r22-8364.html)
- Strength: good. The new DRM-based method allows regular estimation. Note that pre-filling ≠ automatic payment: the poverty gain depends on whether the reform actually reaches non-claimants.

**3.5 Housing (APL, housing costs)**
- APL alone lifts **about 2 million people out of poverty**.
- Since 2000, real rents of recipients rose **+35%** against +17% for APL rent ceilings, and charges +30% against +12% for the APL charges allowance. For a single person in a tight zone, the APL rent ceiling is €297 against an average rent above €570.
- Reforms since 2017 cut APL by **nearly €3 bn**.
- Housing + food absorb about **40%** of poor households' income, against under 27% for the non-poor.
- Source: [CNLE note de cadrage June 2026, §20-22](https://solidarites.gouv.fr/sites/solidarite/files/2026-06/note-de-cadrage-trajectoire-de-baisse-de-la-pauvret%C3%A9-CNLE-juin-2026.pdf)
- DREES: housing allowances −1.1 pt on the rate and −5.1 pts on intensity (2022). — [DREES fiche 03](https://drees.solidarites-sante.gouv.fr/sites/default/files/2025-12/MS2025%20-%20Fiche%2003%20-%20Les%20effets%20des%20transferts%20sociaux%20et%20fiscaux%20sur%20la%20r%C3%A9duction%20de%20la%20pauvret%C3%A9%20mon%C3%A9taire.pdf)
- Caveat: the "2 M" (CNLE) and "−1.1 pt ≈ 0.7 M" (DREES, in sequence after family benefits) figures differ because of decomposition order and definition. Both are plausible and **not contradictory**: the sequential DREES method understates each later instrument.
- Housing-cost poverty does not appear in the monetary rate. The rate is computed on disposable income, which deducts direct taxes but not housing costs ([INSEE IP 2117, definitions](https://insee.fr/fr/statistiques/9019316)), so rent increases hurt living conditions without moving the indicator.

**3.6 Family benefits, child poverty and single-parent families**
- Family benefits lower the **child poverty rate by 7.4 pts** on average, and by **16.2 pts** for single-parent families with ≥2 children. — [HCFEA Conseil de l'enfance et de l'adolescence, avis PLFSS 2026 (29 Oct 2025), citing REPSS 2025](https://hcfea.gouv.fr/sites/hcfea/files/2025-12/hcfea_c_enfance_avis_plfss_2026.pdf). The council opposes freezing family and solidarity benefits.
- Single-parent families: 34.3% poverty rate in 2023 (+2.9 pts). — [CNLE note budget PLF 2026](https://solidarites.gouv.fr/sites/solidarite/files/2025-12/CNLE-note-budget-PLF-2026.pdf)
  - Share of the poor: the same CNLE note says single-parent families "représentent 38 % des personnes vivant sous le seuil de pauvreté" (citing a DREES study of April 2021). INSEE's 2024 table contradicts this: **1.98 M of the 9.82 M poor (about 20%)** live in single-parent families ([INSEE IP 2117, figure 4](https://insee.fr/fr/statistiques/9019316)). Use INSEE's figure.
- The 2023 rise among families is attributed by INSEE to the non-renewal of the exceptional 2022 aids. — [INSEE IP 2117](https://insee.fr/fr/statistiques/9019316)
- Stratégie 2018 child measures (petits-déjeuners, cantine à 1 €, early childhood, obligation de formation 16-18): the France Stratégie committee could not link them to any measurable effect on the poverty rate. — [France Stratégie Rapport 2022](https://solidarites.gouv.fr/sites/solidarite/files/2023-06/fs-2022-rapport-pauvrete-juillet_0.pdf)

**3.7 Employment rate and in-work poverty**
- Unemployment reached **7.1% in 2022**, its lowest in 40 years (−3 pts 2015-2022), but poverty did not fall in the same proportion. CNLE calls this disconnect "l'élément structurel le plus important" of 2015-2022.
- In-work poverty rose from **7.8% (2015) to 8.3% (2023)**, driven by part-time jobs and precarious self-employment. CNLE also names short contracts, temp work and micro-entrepreneurs among the precarious jobs that drove employment growth.
- Women hold nearly 8 in 10 low-wage jobs.
- Source: [CNLE note de cadrage June 2026, §29-31](https://solidarites.gouv.fr/sites/solidarite/files/2026-06/note-de-cadrage-trajectoire-de-baisse-de-la-pauvret%C3%A9-CNLE-juin-2026.pdf)
- Poverty by status, 2024: unemployed 36.1%, salaried 6.9%. — [INSEE IP 2117](https://insee.fr/fr/statistiques/9019316)

**3.8 Minimum wage (SMIC)**
- Groupe d'experts SMIC, report of 28 Nov 2019: simulations show the 2019 prime d'activité increase **reduces poverty more than a SMIC rise of the same value (€100 net a month) or of the same net public cost**. The group recommends revising the SMIC indexation formula, partly so that the SMIC can be better articulated with tools against in-work poverty. — [Groupe d'experts SMIC report 2019, vie-publique copy](https://www.vie-publique.fr/sites/default/files/rapport/pdf/272396.pdf)
- 2025 report: 25 Nov 2025, chaired by Stéphane Carcillo. — [Groupe d'experts SMIC report 2025, vie-publique copy](https://www.vie-publique.fr/files/rapport/pdf/301429_0.pdf) (poverty chapter not read)
- The SMIC rose +0.2% in real terms (annual average) in 2024. — [INSEE IP 2117](https://insee.fr/fr/statistiques/9019316)
- Opposing view: a parliamentary bill proposes a SMIC floor of €2,176 gross from 1 Jan 2027 (+16.55%) and the abolition of the expert group. — [Assemblée nationale, rapport n°3350 (19 Oct 2026)](https://www.assemblee-nationale.fr/dyn/docs/RAPPANR5L17B3350.pdf) (proposal, not law)

**3.9 Activation / conditionality (RSA rénové, loi Plein emploi)**
- Qualitative evaluation commissioned by the DGEFP (Amnyos-Pluricité, July 2023-July 2024, published Nov 2024; 18 pilot territories, monographs on 8):
  - In Sept 2024, **40.1%** of participants had held at least one job within 6 months of entry, and **28.6%** were in employment 6 months after entry (54.2% and 39.1% in "emploi" pathways; 17% and 12.2% in "social" pathways). These are descriptive rates with no counterfactual.
  - The 15-20 h/week target was applied heterogeneously; exemptions reached up to 20% of recipients in some territories.
  - Cost: €600 (6-month "emploi" pathway) to €1,200 (12-month "social" pathway), excluding externalised actions (about €350 on average).
  - Source: [Synthèse transversale, Nov 2024](https://pms.projets.erasme.org/app/uploads/2025/07/Evaluation-de-lexperimentation-de-laccompagnement-renove-des-beneficiaires-du-RSA-Synthese-transversale-Novembre-2024.pdf) (lu, copy hosted by a Lyon metropole project site; the ministry PDF blocks automated access); framing confirmed in [Comité d'évaluation de la loi plein emploi, rapport intermédiaire, Dec 2025](https://www.vie-publique.fr/files/rapport/pdf/301326.pdf)
- DARES/IPP quantitative evaluation (June 2026, 18 volunteer departments, no randomisation, run under pre-reform law and sanctions):
  - The share of RSA recipients followed by France Travail rose about **+2.9 pts** against control zones. Interviews rose by about 0.2-0.3 a month after entry.
  - Participants' salaried employment rose about +3.6 pts, mostly durable jobs; nearly two-thirds of the durable-job effect came from subsidised contracts (contrats aidés).
  - The **net employment effect was not significant**: participants' gains were offset by losses for other RSA recipients in the same labour markets.
  - Source: [IPP report n°68](https://www.ipp.eu/wp-content/uploads/2026/07/Rapport_IPP_evaluation_accompagnement_renove_bRSA-060726.pdf); [IPP synthèse](https://www.ipp.eu/wp-content/uploads/2026/07/Synthese_Rapport_IPP_evaluation_accompagnement_renove_bRSA-1.pdf)
- CNLE criticises the sanctions decree (2025) and warns of "retours à l'emploi contraints, sous peine de perte de droits sociaux", without guarantee of stability or lasting improvement in living conditions. — [CNLE note de cadrage June 2026](https://solidarites.gouv.fr/sites/solidarite/files/2026-06/note-de-cadrage-trajectoire-de-baisse-de-la-pauvret%C3%A9-CNLE-juin-2026.pdf)

**3.10 Territoires zéro chômeur de longue durée (TZCLD)**
- Comité scientifique (Sept 2025, chaired by Y. L'Horty; rapporteurs from DARES and the Haut-commissariat à la Stratégie et au Plan):
  - **4,051 employees in 92 EBE** mid-2025, with 83 territories. Most "n'auraient sans doute pas accédé à l'emploi sinon" (causal effect on employment +74 pts over 24 months).
  - Gross cost about **€26,600 per FTE** (2023), plus a €6,200 start-up endowment. Avoided costs and extra revenues are €12,900-15,300.
  - **Net public cost €11,300-13,700 per FTE**, "loin de la neutralité budgétaire".
  - Exits from EBE are infrequent. The committee recommends a permanent scheme, targeted as a last resort or end-of-career option and on the most exposed territories.
  - Source: [Rapport d'évaluation du comité scientifique, Sept 2025 (vie-publique)](https://www.vie-publique.fr/files/rapport/pdf/300409.pdf). The separate Eval-Lab impact study for the Haut-commissariat gives different cost figures (net €7,989 per beneficiary a year; avoided costs cover about 51% of gross costs). — [Eval-Lab report](https://www.strategie-plan.gouv.fr/files/files/Publications/2025/2025-09-22%20-%20Rapport%20TZCLD/TZCLD%20Eval%20Lab%20Rapport%20%20et%20synthese%20VF%202025-09-22%2015H%20-%201.pdf)
- Cour des comptes (June 2025): public cost per FTE rose from €20,644 (2017) to €28,526 (2023), +38% in six years. The experiment "fait localement la preuve de son utilité" but requires high human and financial means. The Cour recommends bringing it into ordinary law (droit commun) by 2026. — [Cour des comptes, rapport public thématique TZCLD 2016-2024 (vie-publique copy)](https://www.vie-publique.fr/files/rapport/pdf/299186.pdf)
- Poverty effect: **not measured** in the sources found.

**3.11 Basic income / negative income tax**
- **Finland 2017-2018 RCT:** 2,000 unemployed people were randomly selected among those receiving Kela unemployment benefit in Nov 2016. Employment effects were **small**; recipients reported better life satisfaction, less mental strain and a more manageable financial situation. The ministry cautions that the wellbeing gains cannot be attributed with certainty to the basic income (survey response rate 23%), and that second-year employment effects cannot be separated from the introduction of the activation model. — [Finnish Ministry of Social Affairs and Health, May 2020](https://stm.fi/en/-/perustulokokeilun-tulokset-tyollisyysvaikutukset-vahaisia-toimeentulo-ja-psyykkinen-terveys-koettiin-paremmaksi)
  - Register study: participation tax rates fell by 23 pts for full-time work, yet days in employment "remained statistically unchanged" in the first year. — [Verho, Hämäläinen & Kanninen, AEJ: Economic Policy 14(1), 2022](https://www.aeaweb.org/articles?id=10.1257/pol.20200143)
  - None of the sources read reports a poverty-rate effect.
- **France:** an IPP 2018 report, commissioned by 13 departmental councils, simulated basic-income experiment scenarios (simplified benefit replacing RSA and prime d'activité). Full take-up through automatic payment alone was costed at **€2.9 bn** (uncertain); the simplification on top of that at **~€1.5 bn**. — [IPP rapport n°18, June 2018](https://www.ipp.eu/wp-content/uploads/2018/06/revenu-de-base-experimentation-rapport-IPP-juin2018.pdf)
- The bill to authorise the experiment (PPL n°1541) was rejected by the Assemblée nationale on 31 January 2019, after a motion de rejet préalable. — [Assemblée nationale, dossier législatif](https://www.assemblee-nationale.fr/dyn/15/dossiers/experimentation_territoriale_instauration)
- Negative income tax: no recent French evaluation found (see Gaps). The ASU (§3.2) is the live reform close to this logic.

**3.12 Early childhood / education (Heckman)**
- ABC/CARE (North Carolina, from 8 weeks of age to age 5, disadvantaged children): internal rate of return **13.7%**, benefit/cost **7.3** (sensitivity ranges 8.0-18.3% and 1.52-17.40). Outcomes include crime, labour income, IQ, schooling and mothers' labour income. The method combines RCT data with non-experimental data to forecast lifetime benefits. — [García, Heckman, Leaf & Prados, NBER WP 23479 (2017)](https://www.nber.org/papers/w23479) (lu via a university seminar copy of the WP; published in JPE 128(7), 2020, [RePEc](https://econpapers.repec.org/RePEc:ucp:jpolec:doi:10.1086/705718))
- Earlier Perry Preschool estimates: annual social rates of return generally 7-10%. — [Heckman, Moon, Pinto, Savelyev & Yavitz, J. Public Econ. 2010 (Europe PMC)](https://europepmc.org/article/PMC/PMC3145373)
- France: the note "La pauvreté en héritage" (Clément Péruyero, note d'analyse n°158, Feb 2026, Haut-Commissariat à la Stratégie et au Plan) is cited by CNLE on intergenerational transmission. — [CNLE note de cadrage, fn 5](https://solidarites.gouv.fr/sites/solidarite/files/2026-06/note-de-cadrage-trajectoire-de-baisse-de-la-pauvret%C3%A9-CNLE-juin-2026.pdf) (note itself not read)

**3.13 Funding**
- CNLE argues funding should come partly from wealth and inheritance (60% of household wealth inherited in 2021 vs 35% in the 1970s, CAE "Repenser l'héritage" 2021), not only "transferts entre pauvres et modestes". — [CNLE note de cadrage June 2026, §7](https://solidarites.gouv.fr/sites/solidarite/files/2026-06/note-de-cadrage-trajectoire-de-baisse-de-la-pauvret%C3%A9-CNLE-juin-2026.pdf)

### Inferences
**Order of magnitude per lever (static, poverty-rate points):**

| Lever | Effect on rate | Cost / scale | Evidence |
|---|---|---|---|
| Existing transfers in total | −6.9 pts | — | high |
| Prime d'activité 2019-type boost | −0.6/−0.7 pt | ~€3.9 bn, i.e. **~€5.5-6.5 bn per point** | — |
| Full RSA + prime d'activité take-up | −0.7 pt | about €3 bn for the RSA alone (CNLE); IPP 2018 costed full take-up of RSA + prime d'activité at €2.9 bn (uncertain, 2018 rules) | — |
| Stopping under-indexation | avoids +0.2 pt per year of freeze (2019 analogue) | — | — |
| TZCLD | negligible at national scale | 4,000 jobs at ~€12k net each, against 9.8 M poor | — |
| Activation | no proven effect | — | — |
| Early childhood | none within 5 years | — | strong long-run |

- **Target arithmetic** (rough, static, my estimate): reaching 8.0 M poor (CNLE reading of −1.1 M) from 9.8 M means about −1.8 M ≈ **−2.8 pts** on a 63.8 M base. Combining full take-up (−0.7) with a large in-work and minima top-up (~−2 pts) would cost around €10-15 bn/yr static, before behavioural effects. Inference only; no institution has published this costing.
- Targeting efficiency differs sharply. The prime d'activité moves people from just below to just above the threshold (good for the rate, weak on intensity). Minima, APL and family benefits reduce intensity much more. An OGSM KPI on the rate alone would bias choices toward near-threshold instruments; adding intensity corrects this.
- Single-parent families (about 20% of the poor per INSEE, 34% poverty rate) are the highest-leverage target group. Transfers already cut their rate by about 22 pts. The marginal euro there buys more poverty reduction than for single adults, where transfers cut the rate by only 23% in relative terms.

### Gaps
- No institution-published poverty-rate effect for: solidarité à la source (pre-fill) as implemented; the 2025 loi Plein emploi / RSA conditionality; TZCLD; SMIC increases (the 2025 expert report's poverty chapter was not read).
- Cost of full RSA + prime d'activité take-up: CNLE's ~€3 bn for the RSA alone and IPP's €2.9 bn (2018) for both are hard to reconcile; no recent costing of the prime d'activité part was read.
- **EUROMOD/JRC simulations for France:** not searched for lack of budget.
- **OECD child/family benefit comparisons:** found only [OECD "Mieux investir dans les enfants"](https://www.oecd.org/fr/publications/mieux-investir-dans-les-enfants-grace-aux-politiques-sociales-version-abregee_734f77b2-fr/full-report/component-2.html), not read (page returned 403 on 14 Dec 2026).
- **Cour des comptes RSA evaluation (2022):** not retrieved.
- **CAE note specifically on poverty levers:** none found in search.
- Negative income tax: no recent French simulation found.
- Why Belgium (AROP 10.9%) and Czechia (9.6%) are best in class: not researched. Belgium's rate was 14.6-16.4% in 2010-2018 and fell to 10.9% in 2025; Eurostat flags a break in series in 2019 ([ilc_li02](https://ec.europa.eu/eurostat/databrowser/view/ilc_li02/default/table)). How much of the fall the break explains is not researched.
- IPP estimate of the indirect (employment) effects of the 2019 prime d'activité increase: commissioned but not found.

---

## 4. Disagreements (transfers vs activation; SMIC and employment; relative poverty as a goal; work incentives)

### Takeaway
The French evidence base is asymmetric:
- Transfers have robust static effects.
- Activation and employment programmes have weak or no measured poverty effects.
- Employment growth since 2015 did not reduce poverty.

The disagreements are real and institutional:
- **CNLE** wants stronger benefit levels, indexation, take-up and labour-market regulation.
- **Government reforms** (loi Plein emploi, sanctions, ASU) favour employment-first and conditionality.
- **The SMIC expert group** prefers the prime d'activité to SMIC increases.
- **On the indicator**, CNLE wants intensity, deprivation and grande pauvreté alongside the relative rate, while INSEE shows that the relative rate can mislead in the short run.

### Cited Findings
- **Transfers vs activation.**
  - Pro-transfer: CNLE attributes the rise in poverty first to under-indexation of minima and APL, plus labour-market precarisation and less protective reforms (sanctions decree, expulsions). — [CNLE note de cadrage June 2026, §4](https://solidarites.gouv.fr/sites/solidarite/files/2026-06/note-de-cadrage-trajectoire-de-baisse-de-la-pauvret%C3%A9-CNLE-juin-2026.pdf)
  - Activation side: the loi Plein emploi (15-20 h for RSA recipients, generalised 1 Jan 2025) is evidenced so far by the DARES/IPP 2026 evaluation of its pilot: gains for participants (+3.6 pts salaried employment, largely via subsidised contracts) but no significant net employment effect. — [IPP report](https://www.ipp.eu/wp-content/uploads/2026/07/Rapport_IPP_evaluation_accompagnement_renove_bRSA-060726.pdf)
  - Raw descriptive results: 40.1% held a job within 6 months and 28.6% were in employment at 6 months, with no counterfactual. — [Amnyos-Pluricité synthèse, Nov 2024](https://pms.projets.erasme.org/app/uploads/2025/07/Evaluation-de-lexperimentation-de-laccompagnement-renove-des-beneficiaires-du-RSA-Synthese-transversale-Novembre-2024.pdf)
  - No institutional source arguing for activation as the *primary* poverty lever with French poverty-rate evidence was found in this research. The government's rationale (employment as the best exit from poverty) is supported descriptively: unemployed 36.1% poor vs salaried 6.9%. — [INSEE IP 2117](https://insee.fr/fr/statistiques/9019316)
- **Employment ≠ poverty exit (France 2015-2022):** unemployment −3 pts, yet in-work poverty rose from 7.8% to 8.3%. — [CNLE](https://solidarites.gouv.fr/sites/solidarite/files/2026-06/note-de-cadrage-trajectoire-de-baisse-de-la-pauvret%C3%A9-CNLE-juin-2026.pdf)
- **Work incentives.**
  - The prime d'activité was designed to "encourager la reprise, le maintien ou l'accroissement d'une activité". — [DREES ER 1379](https://www.drees.solidarites-sante.gouv.fr/sites/default/files/2026-07/ER1379_Non-recours_PA.pdf)
  - DREES's −6.9 pts is explicitly static and ignores behavioural responses. — [DREES fiche 03, note 6](https://drees.solidarites-sante.gouv.fr/sites/default/files/2025-12/MS2025%20-%20Fiche%2003%20-%20Les%20effets%20des%20transferts%20sociaux%20et%20fiscaux%20sur%20la%20r%C3%A9duction%20de%20la%20pauvret%C3%A9%20mon%C3%A9taire.pdf)
  - Finland: participation tax rates fell 23 pts, yet days in employment were statistically unchanged in the first year. — [Verho et al., AEJ: Economic Policy 2022](https://www.aeaweb.org/articles?id=10.1257/pol.20200143)
- **Minimum wage.**
  - The SMIC expert group says the 2019 prime d'activité increase reduced poverty more than an equivalent SMIC rise. Its reasoning: the prime d'activité is better targeted on the bottom deciles. In 2018, 27% of households receiving it were poor, against only 19% of employees paid under 1.1 times the SMIC hourly wage. A full-time, full-year single worker at the SMIC is above the poverty line. — [Groupe d'experts SMIC 2019](https://www.vie-publique.fr/sites/default/files/rapport/pdf/272396.pdf)
  - Opposing parliamentary proposal: SMIC at €2,176 gross (+16.55%). — [AN](https://www.assemblee-nationale.fr/dyn/docs/RAPPANR5L17B3350.pdf)
- **Is relative poverty the right goal?**
  - INSEE: the relative rate is flat in 2024, but −0.8 pt at a constant threshold. — [INSEE IP 2117](https://insee.fr/fr/statistiques/9019316)
  - France Stratégie: measures raising the median raise measured poverty. — [France Stratégie Rapport 2022](https://solidarites.gouv.fr/sites/solidarite/files/2023-06/fs-2022-rapport-pauvrete-juillet_0.pdf)
  - CNLE wants to go beyond the relative monetary rate, "en dépassant un simple objectif de baisse « statistique » de la pauvreté monétaire", and add intensity, grande pauvreté and deprivation. — [CNLE](https://solidarites.gouv.fr/sites/solidarite/files/2026-06/note-de-cadrage-trajectoire-de-baisse-de-la-pauvret%C3%A9-CNLE-juin-2026.pdf)
  - The EU uses AROPE, a union of income, deprivation and low work intensity. — [Eurostat ilc_peps01n](https://ec.europa.eu/eurostat/databrowser/view/ilc_peps01n/default/table)
  - Countervailing fact: even on the anchored-2008 measure, France worsened 2019-2025 (12.1 → 15.6). — [Eurostat ilc_li22b](https://ec.europa.eu/eurostat/databrowser/view/ilc_li22b/default/table)
- **Take-up via automation: efficiency vs rights risks.** The Sénat flags that automation needs safeguards against data errors (about 2% of DSN carried by the DRM contain an error). — [Sénat r22-836](https://www.senat.fr/rap/r22-836/r22-8364.html)
- **TZCLD: social value vs fiscal cost.**
  - Comité scientifique: make it permanent, but targeted. — [Comité scientifique report](https://www.vie-publique.fr/files/rapport/pdf/300409.pdf)
  - Cour des comptes: costly, and should be brought into ordinary law (droit commun). — [Cour des comptes](https://www.vie-publique.fr/files/rapport/pdf/299186.pdf)

### Inferences
- Keep all candidate levers but tier them by evidence:
  - **Tier 1, quantified static poverty-rate effect:** indexation of minima and APL to the median or rents, take-up (solidarité à la source), prime d'activité, family benefits targeted at single parents.
  - **Tier 2, plausible but unquantified on poverty:** activation, SMIC, TZCLD, housing supply.
  - **Tier 3, long-run:** early childhood.
- A fixed budget envelope that is redistributed "between the poor and the modest" (risk flagged for the ASU) could leave the rate unchanged while shifting who is poor. The ASU design is the single biggest near-term risk or opportunity for the indicator.
- Hidden incentive: governments may favour the relative-rate KPI in years when the median stagnates and avoid it when tax cuts raise the median (2019 case). A pre-committed multi-indicator dashboard removes that discretion.

### Gaps
- Neither the IPP behavioural evaluation of the prime d'activité nor recent French quasi-experimental SMIC studies were retrieved.
- Minimum wage–employment literature (US and French studies): not covered; the unverified from-memory summary was removed at verification.
- No dedicated CAE or OECD position on France's poverty levers was read.
- The JRC/EUROMOD comparison of the poverty efficiency of the French tax-benefit system against best-in-class countries was not retrieved.
