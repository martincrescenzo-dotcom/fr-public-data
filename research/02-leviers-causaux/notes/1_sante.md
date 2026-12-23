> **Archive de travail.** Cette note cite encore des sources retirées le 23 décembre 2026. Liste : `research/data/retraits.jsonl`. Ne pas citer cette note : utiliser `research/GOALS.md`, les rapports des études 2 et 3 et `research/data/`.

# Leviers causaux actionnables : espérance de vie en bonne santé (EVSI), France

Scope: for each moteur of healthy life expectancy, the instruments a public actor sets directly (tax, price rule, regulation, budget line, programme design), with the causal study, the effect size in its own units, and the evidence grade. This complements `research_notes/Leviers et goals OGSM France/1_esperance_vie_bonne_sante.md`; items already sourced there are not redone.

**Evidence grade:** (1) meta-analysis or systematic review of experimental/quasi-experimental studies; (2) RCT; (3) quasi-experiment (DiD, ITS with control, RD, IV, natural experiment); (4) simulation/modelling; (5) observational association only.

**Source status:**
- **lu**: I read the primary document or data myself in this session.
- **résumé**: taken from a search-engine summary of the primary source, or from press coverage.
- **mémoire**: background knowledge, not re-checked here. Do not cite without checking.

Session date: 14 Dec 2026. Source verification pass (14 Dec 2026): every remaining source was opened and re-read; claims resting only on non-blue-chip or unreadable sources were deleted. Log: `research_notes/_verification/02-leviers-causaux__1_sante.jsonl`.

---

## Q0. Cross-cutting gap: has anyone converted French levers into healthy life years?

### Takeaway
Yes, but only for alcohol, and only by simulation (grade 4). The OECD SPHeP-NCD model run for France in 2021 gives the scale of what any single lever can do. Each alcohol policy adds about **two weeks** of healthy life expectancy, and the three most effective ones (checkpoints, tax, minimum price) gain 29,600–44,300 DALYs a year. No French modelling of this kind was found for tobacco, diet or physical activity (HCSP, France Stratégie).

### Cited Findings
- **OECD, "Rapport final sur le modèle international de simulation des politiques de lutte contre la consommation nocive d'alcool – résultats pour la France"** (April 2021; funded by MILDECA and the Délégation à la sécurité routière; SPHeP-NCD microsimulation; annual averages over 2020-2050) — grade 4, **lu** — [OECD 2021 via drogues.gouv.fr](https://www.drogues.gouv.fr/sites/default/files/2022-03/rapport_final_france_avril_2021.pdf). Results by lever:

  | Lever (scenario modelled) | Life years / year | DALYs / year | Health spending saved |
  |---|---|---|---|
  | Tax raising the price of all alcohol by 10% | 20,500 | 35,100 | EUR 4.1 per person per year (EUR 269 m) |
  | Minimum price per unit of alcohol (prix plancher), calibrated on the UK/Scotland design (Griffith et al. 2017; Angus et al. 2015) | 17,200 | 29,600 | EUR 3.6 per person (EUR 237 m) |
  | Roadside sobriety checkpoints | 10,700 | 44,300 | EUR 1.1 per person (EUR 73 m), for EUR 0.57 per person implementation cost |
  | Brief advice in primary care | 8,300 | 12,700 | EUR 1.5 per person (EUR 99 m) |
  | Treatment of dependence | 2,300 | 4,800 | EUR 0.8 per person (EUR 51 m) |

  - Comparator used by the OECD: liver cancer at ages 50-69 cost 88,700 DALYs in 2017.
  - "La plupart des politiques examinées" would raise healthy life expectancy by "environ deux semaines" each, and the effect on healthy life expectancy is larger than on life expectancy.
  - Eliminating harmful drinking altogether would add about 1 year of life expectancy over 2020-2050 and nearly 23 million healthy life years over 30 years.
  - The tax elasticity used comes from an OECD systematic review and meta-analysis of 133 studies and 665 estimates.
- **OECD modelling of the 2016-2020 tobacco package** (tax rises, NRT reimbursement, Mois sans tabac, plain packaging): if maintained, about EUR 578 m saved a year over 2023-2050, EUR 4 returned per EUR 1 invested (OECD 2023) — grade 4, **lu** — [EC/OECD Country Health Profile France 2023, p.11](https://health.ec.europa.eu/system/files/2023-12/2023_chp_fr_english.pdf)
- **OECD, NCD prevention France country note (15 April 2026):** in 2022, obesity prevalence was 14.4% in France vs an OECD average of 18.8%. If France reached top-quartile prevalence on six risk factors (air pollution, harmful alcohol use, obesity, physical activity, smoking, unhealthy diet) from 2026, then on average over 2026-2050 the workforce would gain 136,646 FTEs and annual GDP would be 0.6% higher; there would be 116,040 fewer new NCD cases a year and premature mortality 8.3% lower — grade 4 (microsimulation), **lu (navigateur)** — [OECD France note](https://www.oecd.org/en/publications/the-health-and-economic-benefits-of-tackling-non-communicable-diseases_cf2ee573-en/france_c216b7b9-en.html)

### Inferences
- About two weeks of EVSI per lever means that any multi-year EVSI target implies either dozens of stacked levers or effects outside the modelled risk-factor channel (disability drivers: mental health, musculoskeletal, working conditions).
- The model credits roadside sobriety checkpoints with the most DALYs among the alcohol levers. This lever is rarely discussed in the health debate.

### Gaps
- No HCSP or France Stratégie modelling of levers into EVSI years was found.
- The OECD SPHeP France tobacco and obesity scenario outputs, in DALYs per lever, were not retrieved (OECD site returns 403).

---

## Q1. Tobacco

### Takeaway
Price is the lever with the strongest causal base. IARC puts the price elasticity of cigarette demand at an average of about −0.4 in high-income countries. France's own sales series gives about −0.5. No formal causal evaluation of the 2018-2020 "paquet à 10 €" was found. Plain packaging has a small, low-certainty effect (−0.5 percentage points of prevalence, a single Australian study). The Mois sans tabac attribution rests on self-report. Reimbursed nicotine replacement shows a rise in sales, not a causal effect on quitting.

### Cited Findings
- **Tax and price, IARC Handbook vol. 14 "Effectiveness of tax and price policies for tobacco control" (2011)** — grade 1 (expert systematic review), **lu** (ch. 10 Summary, ch. 11 Evaluation):
  - Price elasticities of cigarette demand in high-income countries "average −0.4"; most US and UK estimates lie between −0.2 and −0.6. In low- and middle-income countries most estimates lie between −0.2 and −0.8.
  - Price responsiveness is generally higher among the poor than the rich in high-income countries, "based largely on evidence from the USA and the United Kingdom"; evidence from other countries is mixed.
  - Tax increases raise tax revenues and improve population health. Tax avoidance and evasion "reduce, but do not eliminate" their public health and revenue impact.
  — [IARC Handbook 14](https://publications.iarc.who.int/384); [ch. 10 Summary PDF](https://publications.iarc.who.int/download/handbook14-10.pdf); [ch. 11 Evaluation PDF](https://publications.iarc.who.int/download/handbook14-11.pdf)
- **France, sales/price time series (Hill C., ex-Institut Gustave Roussy, "Impact de l'augmentation des prix sur la consommation de tabac", 2026 update)** — grade 5 (aggregate before-after ratio, no counterfactual), **lu** — [Hill 2026](https://www.gustaveroussy.fr/sites/default/files/impact_prix_consommation_tabac_2026.pdf)
  - Mean ratio of % change in sales to % change in price, 1950-2025 excluding 2016: **−0.50**, so +10% on price gives −5% on sales (p.53).
  - Real price ×3 and buraliste sales ÷2 between 1990 and 2004. Price ×2.1 and sales ÷2.6 between 2006 and 2025 (p.52).
  - Substitution: when price rises fell mainly on cigarettes (to 2013), +10% on price gave +4.2% on roll-your-own sales (p.53-54).
  - Most experts estimate price acts half on prevalence and half on quantity smoked (OMS 2012). Low-income groups are theoretically more sensitive, "mais ce n'est pas ce qu'on observe en France avec les données disponibles" (p.55).
  - The PNLT 2018-2022 "a été associé à" a price rise well above inflation over 2018-2021 (p.76). No counterfactual estimate.
- **Cross-border and illicit purchases, the main dispute over the French price lever** — **lu**:
  - KPMG's survey of empty packs, commissioned by Philip Morris, Imperial Tobacco, JTI and BAT: 30% foreign packs in 2020, 35% in 2021, 40% in 2022. Its methodology "a été très critiquée" (Hill 2026, p.18-19).
  - Assemblée nationale report (Woerth & Park 2021), using the COVID border closure as a natural experiment: the parallel market is **14-17%** of total consumption (9-12% of manufactured cigarettes, 29-32% of fine-cut tobacco), nearly 30% in border départements — [AN rapport d'information n°4498](https://www.assemblee-nationale.fr/dyn/15/rapports/cion_fin/l15b4498_rapport-information.pdf)
  - INSEE (Hillion 2024), same natural experiment: the border closure generated a **9.5%** surplus of tobacco purchases in mainland France, "probablement une estimation basse" of cross-border purchases. INSEE also notes that most studies agree on a price elasticity of −0.4 to −0.6 — [INSEE DT2024-06](https://www.insee.fr/en/statistiques/fichier/version-html/8172204/DT2024-06.pdf)
  - Hill & Legoupil (BEH 2018): the government assumed an elasticity of −0.75 (−0.85 in Corsica) for the 2018 plan, while observed elasticity "n'a jamais été inférieure à −0,5" — [SpF / BEH 2018 n°14-15](https://www.santepubliquefrance.fr/tabac/article/taxation-et-prix-du-tabac-en-france-et-consequences-sur-la-consommation)
- **The "paquet à 10 €" episode (2018-2020)** — grade 5, **lu**:
  - Annual average price of the best-selling pack: EUR 7.05 (2017), 7.88 (2018), 8.78 (2019), 9.95 (2020), 10.50 (2021) — [OFDT bilan 2019](https://drogues.gouv.fr/sites/default/files/2022-03/bilan-tdb-tabac-2020_v4.pdf); [SpF BEH 2026 n°7](https://beh.santepubliquefrance.fr/beh/2026/7/pdf/2026_7_1.pdf)
  - Daily smoking among 18-75 year-olds: 24.0% in 2019, 25.5% in 2020 (change not significant). Daily smoking among the lowest-income third rose significantly from 29.8% to 33.3% between 2019 and 2020 (COVID confounds this) — [SpF BEH 2021 n°8](https://beh.santepubliquefrance.fr/beh/2021/8/2021_8_1.html)
  - Official buraliste sales (continental France): 54,525 t (2017) and 49,740 t (2018), −8.8% — [OFDT bilan 2018](https://www.drogues.gouv.fr/sites/default/files/2022-03/tableau-de-bord-tabac-annuel_v2019.pdf)
  - No causal evaluation found.
- **Plain packaging, McNeill et al. 2017, Cochrane CD011244 ("Tobacco packaging design for reducing tobacco use")** — grade 1 overall, but the prevalence result rests on one observational study, **lu**. That Australian study (~700,000 participants, up to 1 year after) found a 3.7% fall in the odds of smoking, i.e. **−0.5 percentage points** of prevalence, with **low GRADE certainty**. The review found no evidence that standardised packaging increases use — [Cochrane summary](https://www.cochrane.org/CD011244/TOBACCO_does-standardised-packaging-tobacco-influence-tobacco-use). I did not check whether a later update exists.
- **Mois sans tabac (Guignard et al., BEH 2021; SpF)** — grade 5/weak 3 (repeated cross-sectional Baromètre surveys; attribution is self-reported; no control group described), **lu**:
  - Among 12,477 daily smokers, quit attempts in Q4 rose from 15.9% (2016) to 24.4% (2019).
  - Share of daily smokers with an attempt attributable to the campaign: 2.9% (2016 and 2017), 4.8% (2018), 4.3% (2019). That is about 1.8 million attempts in total.
  - 2023 edition: 2.6% of daily smokers, about 220,000 attempts.
  — [SpF 2016-2019](https://www.santepubliquefrance.fr/tabac/article/tentatives-darret-du-tabac-pendant-loperation-mois-sans-tabac-2016-2019-resultats-des-barometres); [SpF 2023 edition](https://www.santepubliquefrance.fr/tabac/rapportsynthese/tabagisme-efficacite-comportementale-de-mois-sans-tabac-2023-barometre-de-sante-publique-france)
  - International model: the English "Stoptober" 2012 was evaluated on monthly household survey data 2007-2012 (Brown et al. 2014, *Drug Alcohol Depend*): quit attempts in October 2012 were about 50% higher than in other months, about 350,000 extra attempts — **lu** — [PMC3929003](https://pmc.ncbi.nlm.nih.gov/articles/PMC3929003)
- **Reimbursed nicotine replacement (65% reimbursement by Assurance maladie, progressively replacing the EUR 150/year flat sum in 2018)** — grade 5, **lu**:
  - Sales of cessation aids in "équivalents patients traités": +28% in 2017, +25% in 2018 (3.4 million vs 2.7 million).
  - No causal estimate of quitting found — [OFDT, bilan 2018 du tableau de bord tabac](https://en.ofdt.fr/sites/ofdt/files/2023-08/field_media_document-3730-doc_num--explnum_id-28708-.pdf)
  - The efficacy of NRT itself is RCT-grade (Cochrane, Hartmann-Boyce et al. 2018: RR of abstinence 1.55, 95% CI 1.49-1.61, vs control, 133 trials, high certainty) — grade 1, **lu** — [Cochrane CD000146](https://www.cochrane.org/CD000146/TOBACCO_can-nicotine-replacement-therapy-nrt-help-people-quit-smoking). The *reimbursement* lever is the untested part.

### Inferences
- The French elasticity (−0.5) and the international one (−0.4) agree. A 10% real price rise plausibly cuts consumption by 4-5%, about half of it through prevalence. This is the only tobacco lever with a quantified, replicated effect.
- The contested variable is **leakage**: at least 9.5% (INSEE), 14-17% (Assemblée), 35-40% (industry-commissioned KPMG). The industry estimate is the outlier and comes from an interested party. Leakage is highest in border départements, so the price lever's yield there depends on EU tax harmonisation (an EU-level lever, not a national one).
- Hill's finding that low-income French smokers do not respond more contradicts the IARC pattern for high-income countries and is consistent with the 2019-2020 rise among the poorest third. It deserves a targeted study: it bears directly on the equity Goal.

### Gaps
- No DiD or synthetic-control evaluation of the 2018-2020 price path on prevalence.
- No causal evaluation of NRT reimbursement on quitting (an SNDS-based DiD is feasible but not found).

---

## Q2. Alcohol

### Takeaway
Price instruments have the strongest causal base:
- Alcohol tax: meta-analysis (Wagenaar 2009; contested on publication bias by Nelson 2013).
- Minimum unit pricing (MUP): controlled interrupted time series in Scotland (Wyper et al. 2023: −13.4% wholly-attributable deaths).

For France, the OECD model gives 29,600-35,100 DALYs a year for MUP or a 10% tax. The loi Évin has no causal evaluation of its effect on consumption. The Senate's 2024 report judged a higher wine tax "difficilement envisageable en pratique" and proposed further work on MUP with producers; the sector, heard by the Senate, opposes MUP.

### Cited Findings
- **Wagenaar, Salois & Komro 2009, *Addiction*** — grade 1 (meta-analysis of 112 studies, 1,003 estimates), **lu** (abstract) — [PubMed 19149811](https://pubmed.ncbi.nlm.nih.gov/19149811/)
  - Mean reported elasticities: beer −0.46, wine −0.69, spirits −0.80, heavy drinking −0.28.
  - Aggregate-level correlation between price/tax and sales for total alcohol: r = −0.44.
- **Nelson 2013, *Health Economics Review*** disputes it: Wagenaar et al. "fail to address publication bias". Corrected elasticities are beer −0.29, wine −0.46, spirits −0.54, so price/tax policies are "less effective or more costly than previously claimed" — grade 1 (re-analysis), **lu** — [PMC3722038](https://pmc.ncbi.nlm.nih.gov/articles/PMC3722038/)
- **Scotland MUP (£0.50/unit from May 2018)** — **lu**:
  - **Wyper et al., *Lancet* 2023:** controlled ITS with England as control, data Jan 2012 to Dec 2020, grade 3. Deaths wholly attributable to alcohol fell **−13.4% (95% CI −18.4 to −8.3)**. Admissions fell −4.1% (95% CI −8.3 to 0.3), **not statistically significant**. Reductions were seen in the four most deprived deciles — [Glasgow eprint](https://eprints.gla.ac.uk/294764). PHS estimates about 150 deaths and 400 admissions averted a year — [PHS March 2023](https://publichealthscotland.scot/news/2023/march/report-highlights-the-impact-of-minimum-unit-pricing-mup-on-deaths-and-hospital-admissions/)
  - **PHS final report (27 June 2023):** −3% population consumption (retail sales), driven by off-trade cider and spirits. Limited evidence of any reduction among people with alcohol dependence; some on low incomes prioritised spending on alcohol over food. No clear evidence of substantial negative impacts on social harms or on the industry as a whole — [PHS June 2023](https://publichealthscotland.scot/news/2023/june/minimum-unit-pricing-reduces-alcohol-related-harm-to-health)
  - **Contested:** opponents call the findings "selective". Critics argue the mortality conclusion rests on a single study. The UK Statistics Authority said the uncertainty was not reported and the admissions fall was not significant. Off-trade sales value rose while producer revenues fell slightly — [SPICe briefing 2024](https://www.parliament.scot/chamber-and-committees/research-prepared-for-parliament/research-briefings/2024/4/12/2417)
  - Marmot and co-authors (*Lancet* correspondence, Sept 2023) commended the PHS evaluation — **lu** — [UCL Discovery](https://discovery.ucl.ac.uk/id/eprint/10180697/1/Marmot_Commending%20Public%20Health%20Scotland's%20evaluation%20of%20minimum%20unit%20pricing.pdf)
- **France, OECD SPHeP 2021** (see Q0): a +10% price tax gives 35,100 DALYs a year, MUP gives 29,600 — grade 4, **lu**.
- **Loi Évin (1991)** — no study estimating its causal effect on consumption was found:
  - Online experimental survey (Gallopel-Morvan et al., *J Stud Alcohol Drugs* 2022; SpF; n = 2,163 people aged 18-25, each shown three ad conditions): ads with party or sport contexts drew more positive reactions than Évin-compliant "neutral" ads. Randomisation is not described; experimental evidence for an *intermediate* outcome (ad appeal), not for drinking — **lu** — [SpF](https://www.santepubliquefrance.fr/alcool/article/does-french-evin-law-alcohol-advertising-content-reduce-attractiveness-alcohol-young-people-online)
  - Gallopel-Morvan et al., *Addiction* 2016 (ESPAD 2015, 6,642 lycéens): the 2015 version of the law "ne protège pas efficacement les jeunes contre l'exposition à la publicité" — grade 5, **lu** — [OFDT copy](https://www.ofdt.fr/sites/ofdt/files/2023-08/field_media_document-3134-Article_Addiction_FR.pdf)
  - The official evaluation of the 1991 law (Conseil national de l'évaluation, 1999) finds no inflection in the downward trend of alcohol consumption after 1991 ("la baisse de la consommation d'alcool se poursuit après 1991") and calls the effect of advertising limits "difficilement quantifiable": a trend, not an effect — **lu** — [rapport d'évaluation](https://www.vie-publique.fr/files/rapport/pdf/004000708.pdf)
- **Senate MECSS report "La fiscalité comportementale en santé : stop ou encore ?"** (n°638, 29 May 2024) — **lu** — [Sénat](https://www.senat.fr/rap/r23-638/r23-6381.pdf)
  - Raising alcohol tax, especially on wine, "semble donc difficilement envisageable en pratique".
  - Proposition 8: pursue, with producers, reflection on a possible minimum price per unit, notably so that margin increases are not captured by distributors.
  - The sector's representatives, heard by the MECSS, oppose MUP, fearing the extra margin would be captured by distributors.
  - It cites a 2022 simulation for INCa and MILDECA (Étilé dir.): a EUR 0.5 minimum per standard drink would cut consumption by 13.5%, alcohol-attributable cancer mortality by 22%, and raise independent wine producers' profits by 39%.

### Inferences
- Under MUP the extra margin goes to sellers, not to the State; under a tax it goes to the State. The Senate report shows both the sector's fear (distributors capture the margin) and the simulated gain for independent producers. That makes MUP the more politically tradeable lever with the sector in principle, if the margin's destination can be steered.
- The OECD modelling ranks roadside sobriety checkpoints first on DALYs. It is a lever outside the wine-tax conflict.

### Gaps
- The AN debate amendments on MUP were not read. They can be found with the `parlement` MCP (an_scrutins titles containing "prix minimum").
- Updated SpF alcohol-attributable deaths (after 2015): still not found.
- No causal evaluation of the loi Évin on consumption exists, as far as found.

---

## Q3. Diet, sugar, obesity

### Takeaway
French soda taxes changed prices (full pass-through in 2012) but barely changed purchases: at most about −0.5 L per capita per year (Capacci et al. 2019, DiD vs Italy). The 2018 tiered tax produced a small, one-year reformulation (about −6% sugar in new drinks, 2018 only). The UK levy is stronger: tiered, designed to trigger reformulation (−17% to −31% sugar in new drinks), and associated with −8% obesity in Year-6 girls (ITS, association). Nutri-Score has RCT evidence of a real but small effect: +14% purchases of top-third products and +2.5% basket quality on labelled foods.

### Cited Findings
- **French soda tax 2012, Capacci, Allais, Bonnet & Mazzocchi 2019, *PLOS ONE*** — grade 3 (DiD with two Italian regions as control; Kantar/GfK home-scan), **lu** — [PMC6788734](https://pmc.ncbi.nlm.nih.gov/articles/PMC6788734)
  - Pass-through: full for soft drinks, partial for juices.
  - Purchases: "at most a very small reduction", about **0.5 L per capita per year**, which the authors attribute to the low tax rate.
- **Sugar reformulation, Allais, Enderli, Sassi & Soler 2023, *Eur J Public Health*** — grade 3 (DiD on 10,695 new sugar-sweetened drinks in six European countries, 2010-2019), **lu** (abstract, HAL record) — [DOI](https://doi.org/10.1093/eurpub/ckad157)
  - French tax redesign: a **6%** sugar reduction in new drinks, in 2018 only (vs 2017).
  - UK levy (announced 2016, applied 2018): yearly average reductions of 17% to 31% over 2016-2019 (vs 2015).
- **Consortium Soda-Tax (EHESP, PSE, INRAE, USPN, Nantes Université; report May 2024)**, **lu** (key messages): a limited number of reformulations around the 2018 reform; a modest fall in purchase volumes of drinks with added sugar, larger for low-income than for well-off households. The report says it cannot constitute a formal evaluation. Section 3.3 (prices and purchases) figures were not extracted — [EHESP 2024](https://www.ehesp.fr/wp-content/uploads/2024/09/Rapport-recherche_Consortium-Sodatax_2024.pdf)
- **UK Soft Drinks Industry Levy (SDIL), Rogers et al., *PLOS Medicine*, Jan 2023** (not BMJ, as the brief said) — grade 3/5 (ITS on National Child Measurement Programme data, Sept 2013 to Nov 2019, counterfactual from the pre-announcement trend, no control group; the authors call it an "association"), **lu** — [UCL PDF](https://discovery.ucl.ac.uk/10163990/1/journal.pmed.1004160.pdf)
  - Year-6 girls (age 10-11): −1.6 percentage points, an **8% relative fall in obesity prevalence**, about 5,234 cases a year. Largest falls in the two most deprived quintiles (−2.4 pp in the most deprived).
  - No overall change in Year-6 boys (+1.6 pp in the least deprived quintile) or at age 4-5.
  - The authors warn that ITS cannot rule out co-interventions or time-varying confounding.
  - Follow-up by the same team (Rogers et al. 2023, *BMJ Nutrition, Prevention & Health*): hospital admissions for carious tooth extractions in children aged 0-18 fell **12.1%** (95% CI 7.2-17.0) vs counterfactual, −28.6% at ages 0-4 — **lu** (abstract) — [DOI](https://doi.org/10.1136/bmjnph-2023-000714)
- **Nutri-Score, Dubois et al. 2021, *J. Academy of Marketing Science*** — grade 2 (large-scale randomised field trial; 1,266 products, 60 French supermarkets, 1,668,301 purchases, 4 labels compared), **lu** (TSE working-paper version) — [Springer](https://link.springer.com/article/10.1007%2Fs11747-020-00723-5); [TSE WP](https://publications.ut-capitole.fr/id/eprint/34702/1/wp_tse_1088.pdf)
  - Nutri-Score raised purchases of top-third-quality labelled foods by **+14%**, with no effect on medium, low or unlabelled foods.
  - Basket quality of labelled foods improved by **+2.5%** (−0.142 FSA points).
  - Effect sizes were 17 times smaller on average than in comparable laboratory studies.
- **Nutri-Score, Egnell et al. 2021, *BMJ Open*** — grade 2, but a three-arm RCT in an experimental online supermarket with low-income adults (purchase intentions, 336 analysed). Nutri-Score gave the best cart quality, significantly better than reference intakes but **not significantly better than no label** (p = 0.3) — **lu** (abstract) — [PMC7871692](https://pmc.ncbi.nlm.nih.gov/articles/PMC7871692)
- **Nutri-Score is voluntary in France** ("sur la base du volontariat", under EU Regulation 1169/2011) — **lu** — [SpF Nutri-Score](https://www.santepubliquefrance.fr/nutrition-et-activite-physique/nutri-score)

### Inferences
- In France, the tax's *design* (tiered thresholds) matters more than its existence. The UK design (strong tier jump, announced two years ahead) produced larger reformulation and an obesity signal. France's 2012 flat tax did not. This points to the tier structure and rate as the actionable variable, not "a soda tax yes/no".
- The Nutri-Score effect is real but small (+2.5% on labelled baskets). Its main channel is probably reformulation by firms, which the RCT does not capture.

### Gaps
- Soda-Tax consortium 2024 figures (purchases, reformulation after 2018): not extracted.
- No causal link from any French diet lever to EVSI or obesity prevalence.

---

## Q4. Physical activity

### Takeaway
School-based programmes, the most often proposed lever, have **almost no effect** on physical activity: +0.73 min/day MVPA (Cochrane 2021, moderate certainty). The effect on fitness is a little better. Active-travel infrastructure has better quasi-experimental evidence: London's "mini-Holland" schemes added about +41 min/week of walking and cycling (controlled longitudinal DiD). No French causal evaluation was found, either for the extra school sport hours ("30 minutes d'activité physique quotidienne") or for French cycling plans.

### Cited Findings
- **Neil-Sztramko, Caldwell & Dobbins 2021, Cochrane CD007651** — grade 1 (89 studies, 66,752 children aged 6-18), **lu** — [Cochrane](https://www.cochrane.org/evidence/CD007651_do-school-based-physical-activity-interventions-increase-moderate-vigorous-physical-activity-and); [PubMed](https://pubmed.ncbi.nlm.nih.gov/34555181/)
  - MVPA: **+0.73 min/day (95% CI 0.16-1.30)**, moderate certainty: "little to no increase".
  - Sedentary time: −3.78 min/day (CI −7.80 to 0.24, crosses 0; low certainty).
  - VO2max: +1.19 mL/kg/min (low certainty).
  - BMI z-score: −0.06 (low certainty).
- **Aldred, Croft & Goodman 2019, *Transportation Research Part A*, London mini-Holland** — grade 3 (controlled longitudinal study, n = 1,712, 2016-2017), **lu** (abstract) — [LSHTM repository](https://researchonline.lshtm.ac.uk/4653492)
  - "High-dose" residents: **+41.0 min/week** of walking plus cycling vs control after 1 year (95% CI 7.0-75.0), and 24% more likely to have done any cycling in the past week.
- **Aldred, Woodcock & Goodman 2021, *Journal of Transport & Health*** (three follow-up waves, DiD vs other Outer London boroughs) — grade 3, **lu** — [LSHTM](https://researchonline.lshtm.ac.uk/id/eprint/4662943)
  - +41.0 min (wave 1), +44.0 min (wave 2), +41.5 min (wave 3). High-dose residents were 13% more likely to reach 140 min of active travel a week at wave 3.

### Inferences
- Adding *school* PE or sport hours is popular but its evidence base is weak. Infrastructure that changes daily travel has the better causal support. Neither has been linked to disability or EVSI outcomes.
- France's adolescent inactivity gap (2nd worst in the EU, earlier notes) has no lever with demonstrated causal effect in France.

### Gaps
- No evaluation found of the French "30 minutes d'activité physique quotidienne" in primary schools (from 2022) or of the Plan vélo.
- "Sport sur ordonnance" (prescribed physical activity, since 2017): no causal evaluation found.

---

## Q5. Air quality (low emission zones, ZFE)

### Takeaway
German low emission zones (LEZ) have solid quasi-experimental health evidence:
- Margaryan 2021: −2 to −3% patients with cardiovascular disease, larger at 65+.
- Pestel & Wozny 2021: fewer pollution-related hospital diagnoses.

London ULEZ evidence is mixed: a lung-function natural experiment is positive, but one causal study finds no detectable NO2 effect from the 2023 expansion. French ZFE evidence is only prospective health-impact modelling (EQIS, grade 4), plus an Airparif ex-post estimate that the ZFE cut road-traffic emissions by a further 2-6 percentage points (2017-2023).

### Cited Findings
- **Margaryan 2021, *Journal of Health Economics* 76:102402, Germany** — grade 3 (staggered rollout as a natural experiment; outpatient and inpatient care data), **lu** — [PubMed 33383264](https://pubmed.ncbi.nlm.nih.gov/33383264/); [working paper](https://www.hche.uni-hamburg.de/dokumente/research-papers/rp-20-margaryan.pdf)
  - LEZ reduce the number of patients with cardiovascular diagnoses by **2-3%**, more at ages 65+.
- **Pestel & Wozny 2021, *Journal of Environmental Economics and Management*** (not JHE, as the brief said), DOI 10.1016/j.jeem.2021.102512, Germany 2006-2016 — grade 3 (staggered rollout, geo-coded hospital data), **lu** — [DLR](https://elib.dlr.de/143532/)
  - LEZ lower urban air pollution and reduce the share of air-pollution-related diagnoses in hospitals within the zones ("small but statistically significant"), mainly circulatory and chronic lower respiratory diseases.
- **London:**
  - **CHILL cohort (London vs Luton; Wood et al., *Lancet Public Health* 2026)**, prospective parallel cohort, 3,414 children: FEV1 growth was **+10 mL/year (95% CI 5-15)** higher in London, where the ULEZ was introduced — grade 3, **lu** — [Oxford ORA](https://ora.ox.ac.uk/objects/uuid:b62299e3-fdbf-43f7-851b-d45489593ff3/files/s4x51hm895)
  - **Causal study of the 2023 ULEZ expansion (Tong et al., *npj Clean Air* 2025;** weather normalisation + augmented synthetic control): no detectable impact on NO2 and no significant PM2.5 benefit — grade 3, **lu** — [PMC12545172](https://pmc.ncbi.nlm.nih.gov/articles/PMC12545172)
  - **Mayor of London (GLA, March 2025):** in the first year, outer-London roadside NO2 was on average up to −4.8% vs what would have been expected without the London-wide expansion. This is modelled and comes from the policy owner — grade 4, **lu** — [GLA one-year report](https://content.tfl.gov.uk/london-wide-ulez-one-year-report.pdf)
  - **York HEDG WP 22/09 (Beshir & Fichera 2022)**, DiD: the 2019 central-London ULEZ cut NO2 by 12.4% and PM10 by 27% — **lu** — [York WP 22/09](https://www.york.ac.uk/media/economics/documents/hedg/workingpapers/2022/2209.pdf)
- **France:**
  - **Grand Paris ZFE:** Airparif's ex-post evaluation (May 2024, Crit'Air 4 step) estimates that, between 2017 and 2023, road-traffic emissions in the perimeter fell by 42% for NOx with the ZFE vs 36% without (6 points attributable), 23% vs 21% for PM10 (2 points) and 32% vs 29% for PM2.5 (3 points) — grade 4/5, **lu** — [Airparif 2024](https://airparif.fr/sites/default/files/document_publication/20240531_ZFE_MGP_Eval_a_posteriori_web.pdf)
  - ORS Île-de-France/Airparif prospective EQIS with SpF support (Nov 2018): the LEZ would reduce deaths and chronic disease, more so with a wider (A86) perimeter or stricter restrictions — **lu** — [SpF](https://www.santepubliquefrance.fr/les-actualites/zones-de-circulation-restreinte-a-paris-quels-benefices-sanitaires-attendus)
  - Airparif (Jan 2026): removing the current ZFE would expose 40,000 more Franciliens to NO2 limit-value exceedance in 2030 — **lu** — [Airparif](https://www.airparif.fr/sites/default/files/Evaluation_2025_2030_Sans_ZFE_VF.pdf)
- **Burden, SpF EQIS 2021 (2016-2019 data):** nearly **40,000 deaths a year** attributable to PM2.5 (adults 30+) and 7,000 to NO2. That is 7.6 months of life expectancy lost (PM2.5) and 7% of total mortality — grade 4, **lu** — [SpF EQIS page](https://www.santepubliquefrance.fr/air/pollution-atmospherique-evaluations-quantitatives-dimpact-sur-la-sante-eqis-pa); [SpF press](https://www.santepubliquefrance.fr/presse/pollution-de-lair-ambiant-nouvelles-estimations-de-son-impact-sur-la-sante-des-francais). This **confirms** the figure marked [NON VÉRIFIÉ] in the earlier notes.

### Inferences
- The German results (−2 to −3% cardiovascular patients) are the best causal anchor for transposing a health effect to French ZFEs. The effect depends on how much a zone actually cuts concentrations, and the Grand Paris ex-post cut is small (2-6 points of road-traffic emissions).
- French ZFEs are politically contested. Parliament voted to abolish them in the loi de simplification de la vie économique (article 37), but the Conseil constitutionnel struck that article down as a cavalier législatif (décision n°2026-903 DC, 21 May 2026), without ruling on substance — **lu** — [Conseil constitutionnel](https://www.conseil-constitutionnel.fr/decision/2026/2026903DC.htm). The lever with the best transposable evidence survives for now but remains exposed to a dedicated bill.

### Gaps
- No French ex-post causal health evaluation of any ZFE.

---

## Q6. GP access, medical deserts

### Takeaway
Financial installation incentives have weak or no causal effect. The Cour des comptes (Nov 2025) finds about EUR 205 m in 2023 spread over at least 15 schemes, with windfall effects, and a significant effect on density **only in a context of group practice**. IRDES/DREES studies show that MSPs (maisons de santé pluriprofessionnelles) raise GP income and patient-list size without a loss of measured quality, and attract young GPs to under-served areas. No study links GP access to EVSI in France.

### Cited Findings
- **Cour des comptes, "Les aides à l'installation des médecins libéraux" (communication to the Senate, Nov 2025)** — grade 5 (audit, synthesis of evaluations), **lu** — [report PDF](https://www.vie-publique.fr/files/rapport/pdf/300862.pdf)
  - "Au moins quinze" aid schemes, about **EUR 205 m in 2023**, reaching 15,000 doctors and 2,000 students.
  - Windfall effects and stacking of aids.
  - Overlapping zonings raise installation cost "sans augmenter leur nombre".
  - Citing EHESP and Irdes work: aids have a significant effect on density only "dans un contexte d'exercice collectif"; isolated, their impact is weak. The professional environment and local public services weigh heavily in doctors' choice.
  - Recommends ending the BNC tax exemption in France Ruralités Revitalisation (FRR), ZFU and AFR zones from 1 Jan 2026.
  - Cour des comptes May 2024 (organisation territoriale des soins de premier recours): aids are "peu ciblées" and should become "plus sélectives et ciblées"; it also recommends conditioning new installations in well-served zones on part-time practice in under-served zones — **lu** — [vie-publique](https://www.vie-publique.fr/files/rapport/pdf/294141.pdf)
- **IRDES / DREES, MSP effects** — grade 3 (exact matching + models with individual and time fixed effects), **lu**:
  - Cassou, Mousquès & Franc (DREES ER 1193 and IRDES QES 258, May 2021): over 2008-2014, income of GPs in MSPs grew faster, through faster growth of patient lists and capitation, with no significant difference in consultations and no deterioration of ROSP quality indicators. 1,300 MSPs were created in 2008-2020, mostly in medically under-served areas — [DREES ER 1193](https://drees.solidarites-sante.gouv.fr/sites/default/files/2021-05/ER1193.pdf); [IRDES QES 258](https://www.IRDES.fr/recherche/questions-d-economie-de-la-sante/258-l-exercice-en-maison-de-sante-pluriprofessionnelle-a-un-effet-positif-sur-les-revenus-des-medecins-generalistes.pdf)
  - Chevillard & Mousquès (IRDES QES 247, March 2020), comparing territories with and without MSPs: in low-access territories, MSPs bring a better evolution of GP supply and attract more young GPs (under 40 or 45). In peri-urban areas arrivals exceed departures; in fragile rural margins MSPs only attenuate the decline from retirements — [IRDES QES 247](https://www.irdes.fr/recherche/questions-d-economie-de-la-sante/247-les-maisons-de-sante-attirent-elles-les-jeunes-medecins-generalistes-dans-les-zones-sous-dotees-en-offre-de-soins.pdf)
  - Mousquès & Daniel (QES 211, 2015): quality of practice in ENMR group sites vs controls, 2009-2012. Figures not extracted — [IRDES QES 211](https://www.IRDES.fr/recherche/questions-d-economie-de-la-sante/211-l-impact-de-l-exercice-regroupe-pluriprofessionnel-sur-la-qualite-des-pratiques-des-medecins-generalistes.pdf)
- **Regulation of installation:** the French precedent is the "zonage infirmier" for nurses, applied nationwide since 2012 (restrictions in better-served zones, incentives in deficit zones). IRDES (Duchaine, Chevillard & Mousquès 2022) finds a positive effect, but complementary measures are needed to attract nurses to the least-served territories — **lu** — [IRDES QES 270](https://www.IRDES.fr/recherche/questions-d-economie-de-la-sante/270-inegalites-territoriales-de-repartition-des-infirmieres-liberales.pdf). No causal study of GP regulation exists, since it has not been applied in France.

### Inferences
- The actionable variable is **group-practice design** (MSP funding, ACI coordination payments), not cash incentives. This matches the earlier DREES finding that financial considerations play "a more minor role".
- The link from GP access to EVSI is unquantified. France's treatable mortality is already among the EU's lowest, so the marginal return in healthy years is likely small (inference, as in earlier notes).

### Gaps
- The underlying causal studies the Cour des comptes cites were not read.
- The size of the nurse-zoning effect was not extracted.

---

## Q7. Mental health and musculoskeletal disorders: what drives disability in France, and which levers have causal evidence

### Takeaway
GBD 2019 for France (Francis-Oliviero et al., *Lancet Reg Health Eur* 2024) names **mental disorders (depressive, anxiety)** and **musculoskeletal disorders (low back pain)** as the two leading causes of years lived with disability (YLDs). Cause-level YLD numbers for France were not retrieved. The only French mental-health lever with a causal-type evaluation is **VigilanS** (re-contact after a suicide attempt): about −38% repeat attempts at 12 months. "Mon soutien psy" has no effect evaluation. For low back pain, exercise therapy has moderate-certainty RCT evidence, and a mass-media campaign in Victoria (Australia) has quasi-experimental evidence; the French campaign has none.

### Cited Findings
- **GBD 2019 France, Francis-Oliviero, Constantinou, Haneef et al., *Lancet Regional Health – Europe*, Feb 2024** — **lu** (SpF press page and paper abstract) — [SpF press 20 Mar 2024](https://www.santepubliquefrance.fr/en/press/a-study-health-status-french-population-covid-19-pandemic-help-policymakers-reduce-burden); [PMC11129279](https://pmc.ncbi.nlm.nih.gov/articles/PMC11129279/)
  - Leading YLD causes: mental disorders (depressive and anxiety) and musculoskeletal disorders (low back pain). Leading causes of years of life lost: neoplasms and cardiovascular disease.
  - DALYs per 100,000 fell from 25,192 (1990) to 18,782 (2019).
  - HALE rose from 67.0 to 71.5 (4th of 23 in Western Europe); life expectancy from 77.2 to 82.9 (7th).
- **GBD 2021, global (*Lancet* 2024):** the top three causes of YLDs are low back pain, depressive disorders and headache disorders. Over 2010-2021, age-standardised DALY rates rose most for anxiety disorders (+16.7%), then depressive disorders (+16.4%) — **lu** — [PMC11122111](https://pmc.ncbi.nlm.nih.gov/articles/PMC11122111/)
- **VigilanS (brief-contact intervention after a suicide attempt)** — **lu**
  - National evaluation 2015-2017 in six pioneer territories (SpF, Sept 2023), grade 3 (23,146 patients, about half exposed and half not): **−38% risk of repeat suicidal act at 12 months** (ED visit, hospitalisation or suicide death), regardless of sex or prior attempts. Health economics: EUR 1 invested saves EUR 2 — [SpF press](https://www.santepubliquefrance.fr/presse/prevention-du-suicide-vigilans-un-dispositif-efficace-face-au-risque-de-recidives-des)
  - Auvergne-Rhône-Alpes (BEH, 10 Sept 2024, SNDS 2017-2021), grade 3/5 (before-after with a control group): −40.7% (95% CI −59.2 to −15.1) in the 6-month repeat rate in partner hospitals, not found in the control group, against a region-wide downward trend — [BEH 2024/15](https://beh.santepubliquefrance.fr/beh/2024/15/pdf/2024_15_3.pdf)
- **Mon soutien psy (up to 12 reimbursed psychologist sessions at EUR 50 since June 2024):**
  - Ministry answer to AN written question 7112 (JO, 10 June 2025): 3.1 million sessions since 2022; 586,858 patients and 5,217 psychologists at end-February 2025. The deputy's question states that in 2023 fewer than 10% of people with a moderate psychological need reported using it. No causal evaluation — **lu** — [AN QE 7112](https://questions.assemblee-nationale.fr/dyn/17/questions/QANR5L17QE7112.pdf)
- **Low back pain levers** — **lu**:
  - Exercise therapy for chronic low back pain: grade 1, Cochrane, Hayden et al. 2021: pain −15.2 points on 0-100 (95% CI −18.3 to −12.2) vs no treatment, usual care or placebo, moderate certainty, meeting the review's 15-point threshold for clinical importance — [Cochrane CD009790](https://www.cochrane.org/CD009790/BACK_exercise-therapy-chronic-low-back-pain)
  - Victoria (Australia) mass-media campaign, Buchbinder et al., *BMJ* 2001: grade 3 (before-after with an adjacent state as control), better beliefs and a clear decline in back-pain claims, days compensated and medical payments — [PMC33390](https://pmc.ncbi.nlm.nih.gov/articles/PMC33390)
  - French Assurance maladie campaign "Mal de dos ? Le bon traitement, c'est le mouvement" (from Nov 2017): followed only by BVA opinion surveys, no causal evaluation found — [CRAMIF press release, Sept 2019](https://www.cramif.fr/sites/default/files/2019-10/communique-de-presse-1er-resultats-campagne-mal-de-dos-20190920.pdf)

### Inferences
- The moteurs that drive the *indicator* (GALI limitation) are mental and musculoskeletal. The levers with the strongest causal evidence (tobacco, alcohol, sugar prices) act mainly on mortality and chronic disease. This is the central mismatch for an EVSI Goal: the best-evidenced levers are not aimed at the biggest disability drivers.
- VigilanS is a programme-design lever with a quasi-experimental effect and a positive return. Its EVSI effect is unmodelled.

### Gaps
- GBD France YLDs by cause (numbers and ranks for GBD 2021 or 2023) were not retrieved. Use [IHME GBD Results](https://vizhub.healthdata.org/gbd-results/) (interactive, not fetchable).
- No causal evaluation of Mon soutien psy, PTSM territorial projects, or the "Mal de dos" campaign.
- Working conditions (musculoskeletal, psychosocial risks) and levers such as the compte professionnel de prévention (C2P) or ergonomic regulations: no causal study found in this session.

---

## Q8. Screening, vaccination, working conditions, loneliness

### Takeaway
- **Loneliness:** interventions reduce loneliness itself by a small-to-moderate amount in RCTs (SMD about −0.5 short-term, low or very low certainty). Randomised designs show smaller effects than uncontrolled ones. No link to health or EVSI outcomes is established.
- **Screening/vaccination and working conditions:** this session found nothing causal for France beyond the earlier notes.

### Cited Findings
- **Loneliness interventions** — grade 1, **lu**:
  - Masi et al. 2011, *Personality and Social Psychology Review*: randomised comparisons yield smaller effects (mean −0.198) than pre-post (−0.367) or non-randomised designs (−0.459) — [PMC3865701](https://pmc.ncbi.nlm.nih.gov/articles/PMC3865701)
  - Lasgaard et al., *American Psychologist* 2026 (preregistered meta-analysis of 280 studies): 122 RCTs give a short-term SMD of **−0.50** (95% CI −0.60 to −0.39) on loneliness. Psychological interventions are the most effective (moderate effect); skills training, social network and social support interventions show small-to-moderate effects. GRADE certainty low or very low — [PubMed 41129341](https://pubmed.ncbi.nlm.nih.gov/41129341/)
- **Working conditions:** no causal evidence collected (gap).

### Gaps
- French cancer screening participation rates and any causal evaluation of invitation designs (e.g., mailed FIT kits), not retrieved.
- Causal studies of working-conditions levers on disability in France, not retrieved.
- No intervention study links reduced loneliness to EVSI.

---

## Q9. Gap: why does the EU-27 HLY average jump in 2024?

### Takeaway
The jump is mostly **series breaks**, not real health gains. Eurostat flags 2024 values with "b" (break) for **Spain, Italy, Denmark, Portugal and Romania**, and these countries show the largest one-year rises:

| Country | Women | Men |
|---|---|---|
| Spain | +6.8 | +6.2 |
| Italy | +4.2 | +4.4 |
| Denmark | +5.8 | +6.5 |
| Portugal | +5.6 | +4.8 |
| Romania | +7.0 | +4.6 |

Eurostat's EU-SILC metadata confirms that Italy, Portugal and Denmark revised the GALI question (variable PH030) or their general health questions to follow EU guidance. The EU average rose by +2.2 (women) and +2.0 (men). France has no 2024 break, so the apparent fall of France "below the EU average" in 2024 is largely an artefact. It should not be read as a deterioration.

### Cited Findings
- **Eurostat table hlth_hlye** (updated 17 July 2026), HLY at birth — **lu**, API data pulled in this session — [Eurostat API hlth_hlye](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hlth_hlye?sinceTimePeriod=2021&format=JSON&lang=EN)

  Women (flag letters as published):

  | | 2021 | 2022 | 2023 | 2024 |
  |---|---|---|---|---|
  | EU27 | 64.2 | 62.8b | 63.3bep | 65.5 |
  | ES | 62.6 | 60.6 | 61.8 | 68.6b |
  | IT | 68.5 | 67.8 | 69.6 | 73.8b |
  | DK | 54.8 | 54.6 | 55.4 | 61.2b |
  | PT | 57.4 | 58.0bp | 58.3 | 63.9b |
  | RO | 58.2 | 59.3e | 58.9e | 65.9be |
  | LT (no break flag) | | | 62.9 | 67.0p |
  | EL (no break flag) | | | 67.3 | 70.8 |
  | FR | 66.9 | 65.2bp | 64.1p | 63.7p |

  Men: EU27 62.8 → 64.8 (+2.0); ES +6.2; IT +4.4; DK +6.5; PT +4.8; RO +4.6; FR 63.5p → 63.5p.

  Other notes:
  - Germany had breaks in 2022 and 2023 ("bu" and "b"), and FR had a break in 2022.
  - The EU 2023 value is flagged estimated and provisional ("ep").
  - Luxembourg has no data for 2023-2024.
- **Eurostat EU-SILC metadata (ilc_sieusilc, updated 19 Dec 2025)** — **lu** — [Eurostat ilc metadata](https://ec.europa.eu/eurostat/cache/metadata/en/ilc_sieusilc.htm)
  - Italy: "a break in the series was reported for variable PH030 in 2024", after revising the severe-limitation item.
  - Portugal: PH030 "was revised according to EU-SILC guidelines".
  - Denmark: general health questions "changed to better align with Eurostat recommendations" (PH010, PH030).
  - No note was found for Spain or Romania, though both are flagged "b" in the data.
- **Eurostat HLY metadata (hlth_hlye_esms)** was last updated **30 Jan 2020**, so it does not document the 2024 breaks. It warns generally that the GALI implementation "hampers comparison in time for some countries" (6-month reference period, own activities vs usual activities, 2 vs 3 answer categories, filter on longstanding illness) — **lu** — [hlth_hlye ESMS](https://ec.europa.eu/eurostat/cache/metadata/en/hlth_hlye_esms.htm)
- The OECD/EC *Health at a Glance: Europe 2026* quotes the 2024 EU values (65.5 years for women, 64.8 for men) and warns that the comparability of healthy life years "across countries and over time is limited" because of variations in the EU-SILC survey questions. It notes that some countries (including France) still used the original single question in 2024 — **lu (navigateur)** — [OECD HaaG Europe 2026](https://www.oecd.org/en/publications/health-at-a-glance-europe-2026_64707ff8-en/full-report/healthy-life-expectancy-at-birth-and-at-age-65_6e9e4ebb.html)

### Inferences
- Rough population-weighted arithmetic (my calculation, assuming the EU value is approximately population-weighted, populations about IT 59 m, ES 48 m, RO 19 m, PT 10.6 m, DK 6 m, EU 450 m): the five break countries account for about **+1.8 of the +2.2 years** of the women's EU rise. Italy and Spain alone account for about +1.3. The rest of the EU rose by roughly +0.6, partly driven by unflagged jumps in Lithuania and Greece, whereas France was flat.
- The earlier report's statement that the EU jump came "sans rupture de série signalée" is **wrong**. The breaks are flagged in the data table, though not in the stale ESMS file. For OGSM purposes, France vs EU 2024 is not comparable to France vs EU 2023.

### Gaps
- The nature of the Spain and Romania 2024 changes (national quality reports) was not read.
- Eurostat's exact EU aggregation method (population weighting) was not verified.

---

## Q10. Gap: recent EVSI series by social category or diploma

### Takeaway
No recent official series found. DREES's annual EVSI publications (ER 1323, Dec 2024; ER 1363, Jan 2026) give national values only, with no breakdown by diploma, occupation or income.

### Cited Findings
- DREES ER 1363 (Jan 2026) and ER 1323 (Dec 2024): national values only — **lu** — [DREES ER 1363 PDF](https://www.drees.solidarites-sante.gouv.fr/sites/default/files/2026-01/ER1363_esperance_de_vie_sans_incapacit%C3%A9_0.pdf); [DREES ER 1323](https://www.drees.solidarites-sante.gouv.fr/sites/default/files/2024-12/ER1323M.pdf)

### Gaps
- An EVSI by diploma or income could be computed from SRCV microdata (GALI by diploma) combined with INSEE life tables by diploma. No published series was found. Cambois/INED work on disability-free life expectancy by occupation, including any update after 2008, was not located in this session.

---

## Q11. Gap: Marmot Review (verification)

### Takeaway
Verified. *Fair Society, Healthy Lives* (2010) reports that people in England's poorest neighbourhoods die on average seven years earlier than those in the richest, and that the average difference in disability-free life expectancy is **17 years**. The review recommended "proportionate universalism", with two policy goals and six policy objectives.

### Cited Findings
- 2010 review: seven-year life expectancy gap and 17-year disability-free life expectancy gap between the poorest and richest neighbourhoods; two policy goals and six policy objectives — **lu** — [full report PDF](https://data.parliament.uk/DepositedPapers/Files/DEP2016-0664/fair-society-healthy-lives-full-report.pdf)
- Marmot co-signed a *Lancet* letter (Sept 2023) commending the PHS MUP evaluation (see Q2) — **lu** — [UCL Discovery](https://discovery.ucl.ac.uk/id/eprint/10180697/1/Marmot_Commending%20Public%20Health%20Scotland's%20evaluation%20of%20minimum%20unit%20pricing.pdf)

### Inferences
- The Marmot Review is a framework and a description of the gradient (grade 5). It is not causal evidence for any specific lever.

### Gaps
- Later updates of the English gradient (Marmot Review 10 Years On, 2020; any 2026 figures) were not read: the copies found were unreachable.

---

## Summary table (for the report writer)

| Moteur | Actionable lever | Best causal study (design, country, year) | Effect, in its own units | Grade | Status |
|---|---|---|---|---|---|
| Tobacco | Excise tax / price | IARC Handbook 14 (2011); Hill 2026 (FR series) | Elasticity average −0.4 (HIC); FR −0.50 | 1; 5 | lu |
| Tobacco | Plain packaging | McNeill 2017 Cochrane (1 AU study) | −0.5 pp prevalence, low certainty | 1 (weak base) | lu |
| Tobacco | Mois sans tabac | Guignard BEH 2021 (FR) | 2.9-4.8% of smokers self-attribute an attempt | 5 | lu |
| Tobacco | NRT reimbursement 2018 | none causal (OFDT sales) | +25% treatment sales 2018 | 5 | lu |
| Alcohol | Tax (+10% price) | Wagenaar 2009 MA; OECD SPHeP FR 2021 | Elasticities −0.46 to −0.80 (smaller after bias correction); 35,100 DALYs/yr FR | 1; 4 | lu |
| Alcohol | Minimum unit price | Wyper 2023 Lancet (controlled ITS, Scotland); OECD FR | −13.4% wholly-attributable deaths; 29,600 DALYs/yr FR | 3; 4 | lu |
| Alcohol | Roadside sobriety checkpoints | OECD SPHeP FR 2021 | 44,300 DALYs/yr | 4 | lu |
| Alcohol | Loi Évin (marketing) | Gallopel-Morvan 2022 online experiment (ad appeal only) | Neutral ads less attractive | 2 (weak; intermediate outcome) | lu |
| Diet | Soda tax (FR 2012) | Capacci 2019 (DiD vs Italy) | ≤ −0.5 L/capita/yr | 3 | lu |
| Diet | Tiered sugar levy (UK) | Rogers 2023 PLOS Med (ITS) | −8% obesity in Year-6 girls | 3/5 | lu |
| Diet | Nutri-Score | Dubois 2021 (RCT, 60 FR stores) | +2.5% labelled-basket quality | 2 | lu |
| Physical activity | School PA programmes | Neil-Sztramko 2021 Cochrane | +0.73 min/day MVPA | 1 | lu |
| Physical activity | Active-travel infrastructure | Aldred 2019 (controlled longitudinal, London) | +41 min/week | 3 | lu |
| Air | Low emission zones | Margaryan 2021 JHE; Pestel & Wozny 2021 JEEM (DE) | −2 to −3% cardiovascular patients | 3 | lu |
| GP access | Installation aids | Cour des comptes 2025 | Effect only with group practice | 5 | lu |
| GP access | MSP funding | Cassou/Mousquès 2021 (matching, fixed effects); Chevillard/Mousquès 2020 | +GP income and patient lists, quality unchanged; more young GPs in low-access areas | 3 | lu |
| Mental health | VigilanS | SpF 2023 (exposed vs non-exposed, FR) | −38% repeat attempts at 12 months | 3 | lu |
| Mental health | Mon soutien psy | none | — | — | lu |
| Loneliness | Psychological interventions | Lasgaard 2026 Am Psychol MA (122 RCTs) | SMD −0.50 on loneliness (short-term) | 1 | lu |
