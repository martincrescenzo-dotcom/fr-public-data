> **Archive de travail.** Cette note cite encore des sources retirées le 23 décembre 2026 (non lues, ou revues de second rang lues en résumé). Liste : `research/data/retraits.jsonl`. Ne pas citer cette note : utiliser `research/03-pauvrete/` et `research/data/`.

# Causally evidenced, actionable levers to reduce the French poverty rate (transfers, take-up, housing, family/childcare, taxation, SMIC)

Research date: 14 Dec 2026. This file builds on `Leviers et goals OGSM France/2_pauvrete.md` and `6_complements_demande_smic_hly.md`. Items already sourced as "lu" there are only referenced here, not redone. They are marked "(déjà lu, note précédente)".

Source verification: 14 Dec 2026. Every link below was opened and read; claims resting on non-blue-chip or unreadable sources were replaced or deleted. Log: `research_notes/_verification/02-leviers-causaux__2_pauvrete.jsonl`. "Déjà lu" items depend on the verification of the earlier note.

**Conventions**

Status of each claim:
- **[lu]** means I read the primary text or page. "lu (version …)" names the version read when the original link was blocked.

Causal grade:
- **G1**: meta-analysis or systematic review of experimental or quasi-experimental studies.
- **G2**: RCT.
- **G3**: quasi-experiment.
- **G4**: static microsimulation. It gives the mechanical effect only, with no behavioural or price response.
- **G5**: observational or descriptive.

Two definitions apply throughout. A **moteur** is an intermediate outcome, which is not actionable (take-up rate, benefit level relative to the median, rents paid by poor households). A **levier** is an instrument that a public actor sets directly.

---

## 1. Take-up: which procedural levers causally raise benefit take-up (moteur = taux de recours)?

### Takeaway
**Application assistance and automatic or pre-filled procedures raise take-up. Information letters alone have mixed effects and are often null.**
- The only French RCT on benefit claiming (CNAF "Rendez-vous des droits élargi", Castell, Gurgand, Imbert & Tochev) finds that meeting a CAF social worker raised receipt of any new benefit by **+8.2 pp** (+29%). The gain came from the benefits where the worker could help file the claim in the meeting.
- The US RCTs say the same thing. In Finkelstein & Notowidigdo, information alone took enrolment from 6% to 11%, and information plus assistance took it to 18%. Six pre-registered California EITC nudge trials covering about 1 M people found **no detectable** effect (Linos et al. 2022).
- Two warnings recur across studies: these interventions **do not reach the poorest eligible households first**, and France's flagship procedural lever (*solidarité à la source*, pre-filled declarations since March 2025) has **no causal evaluation yet**.
- The static ceiling is known from the earlier note (déjà lu): full RSA plus prime d'activité take-up would cut the poverty rate by **0.7 pt**.

### Cited Findings

**France**
- **RCT (G2), CNAF "Rendez-vous des droits élargi" (RDVDE), Castell, Gurgand, Imbert & Tochev; J-PAL policy briefcase, Feb 2025** [lu]:
  - Sample: **60,000 low-income job seekers** from the unemployment register, randomised to an invitation or no invitation.
  - Letter variants added information on benefits or anti-stigma messaging.
  - About **21%** of invitees attended a meeting. **Neither** the information variant nor the anti-stigma variant raised attendance.
  - Effect of attending, six months later: **+8.2 pp (+29%) on receiving any new benefit**. This was driven by **+7.0 pp (+44%) on income benefits** (RSA, prime d'activité) and **+2.6 pp (+21%) on family benefits**.
  - **No effect on health benefits**, which another agency delivers, so social workers could not help file them in the meeting.
  - Mechanism: income benefits had the longest forms (about 400 fill-in fields) and were among the benefits with the largest rise in applications. The authors conclude that application complexity, not information or stigma, was the principal, "though not necessarily the only", barrier.
  - A second arm (online eligibility simulator, 40,000 people) did not raise take-up.
  - Application success rate was **2.2 pp lower** in the treated group, against 90% in the comparison group.
  - **Targeting worsened**: people with less to gain were more likely to attend.
  - Source: [J-PAL Briefcase, Feb 2025](https://povertyactionlab.org/sites/default/files/publication/4842_Briefcase_02.04.25_Final.pdf)
  - The same brief cites DREES: RSA non-take-up **36% in 2018**, and as high as **68%** for the associated in-work benefit. — [J-PAL Briefcase](https://povertyactionlab.org/sites/default/files/publication/4842_Briefcase_02.04.25_Final.pdf)
- **RCT (G2), Chareyron, Gray & L'Horty, *Revue d'économie politique* 128(5), 2018, pp. 777–805 (WP 2017)** [lu (authors' full paper, March 2017 version)]:
  - Sample: **4,032** households entering the RSA in Seine-et-Marne, Oct 2014 to Mar 2015. Arms: standard letter, simplified letter, and a "salient information" letter stressing what the interview offers (free transport benefit, a single case worker).
  - **Outcome: attendance at the RSA guidance interview, not RSA take-up itself.** For men under 28, the salient-information letter raised attendance from **55% to almost 67%** (+11.6 pp). The simplified letter had no significant effect, and there were no significant effects for older people or women. The young-men result does not survive a Bonferroni correction.
  - The authors conclude that costless letters work only if targeted by household attributes.
  - Sources: [TEPP WP 17-01 (IDEAS)](https://ideas.repec.org/p/tep/teppwp/wp17-01.html); [authors' full paper (AFSE 2017)](https://afse2017.sciencesconf.org/143605/article_Sylvain_Chareyron.pdf); [REP listing](https://econpapers.repec.org/article/cairepdal/redp_5f285_5f0777.htm)
  - Correction to the brief: this is evidence on **activation-meeting take-up**, not on benefit take-up.
- **Solidarité à la source** (pre-filled quarterly RSA and prime d'activité declarations from payroll data, nationwide since March 2025). Cnaf one-year review, 18 Mar 2026 [lu]; grade **G5 (descriptive)**:
  - About **6.4 M** recipients have pre-filled declarations. At launch 5.4% of declarations were flagged; in **Jan 2026, 96%** were validated without modification.
  - 2025 targeted campaign: **~100,000** APL recipients were told they might be eligible for the prime d'activité. A quarter started a claim within 3 months, and **10,500** now receive it.
  - There is **no control group**, so the 10,500 cannot be attributed to the campaign.
  - Source: [Cnaf, "Solidarité à la source, un an après"](https://caf.fr/professionnels/presse/publications/solidarite-la-source-un-apres-les-5-enseignements-cles-d-une-reforme-qui-transforme-l-acces-aux)
- Since 8 Jul 2026, pre-filling also applies to **first applications**, for applicants who already receive a Caf benefit. — Cnaf press release, 8 Jul 2026 [lu]: [Cnaf](https://caf.fr/professionnels/presse/publications/rsa-et-prime-d-activite-les-ressources-desormais-preremplies-des-la-premiere-demande)
- The interim evaluation report of the "Territoires zéro non-recours" experiment (July 2026) cites the latest DREES estimates (Gayet 2026, end 2021): RSA non-take-up **33–37%** (about 560,000 households), prime d'activité **48–52%** [lu]. — [vie-publique rapport 305535](https://www.vie-publique.fr/files/rapport/pdf/305535.pdf)
- **Automatic attribution of the Complémentaire santé solidaire (CSS/C2S) to RSA recipients** (since 1 Jan 2022, on the RSA claim) [lu]; grade **G5**:
  - CNLE (Dec 2025): the automation "a porté ses fruits", with an estimated **80%** take-up in 2023 among RSA recipients and **217,573** households opening a right in 2024 (+25% on 2023).
  - DREES (Ines) CSS non-take-up moved from **46% (2020) to 44% (2021)**, which predates the 2022 reform.
  - Sources: [Avis CNLE C2S 2025](https://solidarites.gouv.fr/sites/solidarite/files/2026-01/Avis-CNLE-C2S-2025.pdf); [DREES MS 2023 fiche 36](https://www.drees.solidarites-sante.gouv.fr/sites/default/files/2023-09/MS2023-Fiche%2036%20-%20La%20compl%C3%A9mentaire%20sant%C3%A9%20solidaire%20%28CSS%29.pdf)
  - The presumption of right to paid C2S was extended to ASS and ACEJ recipients from 1 Jul 2026, under conditions (ASS: living alone without children; ACEJ: non-taxable household) [lu]. — [service-public.gouv.fr](https://www.service-public.gouv.fr/particuliers/actualites/A18983)
  - CNLE (proposition 4) asks to generalise automatic C2S attribution to all minima sociaux recipients on the RSA model [lu]. — [Avis CNLE C2S 2025](https://solidarites.gouv.fr/sites/solidarite/files/2026-01/Avis-CNLE-C2S-2025.pdf)
- Counter-lever (sanctions reduce take-up): Chareyron, Le Gall & L'Horty (2021 WP; *Revue économique* 73(5), 2022) find that RSA sanction notices raise participation in insertion activities but **also raise RSA non-take-up**; benefit reductions raise non-take-up less than suspensions [lu, abstract; G3]. — [HAL wp hal-03240760](https://ideas.repec.org/p/hal/wpaper/hal-03240760.html)

**International**
- **RCT (G2), Finkelstein & Notowidigdo, *QJE* 134(3), 2019** [lu (working paper, May 2018)]:
  - About **30,000** likely-eligible, non-enrolled elderly people in Pennsylvania.
  - Nine-month SNAP enrolment: **6% (control), 11% (information only), 18% (information plus application assistance)**.
  - The WP version gives about **$20** per additional enrollee for information and about **$60** for information plus assistance.
  - The marginal enrollees were **less needy** (lower benefits, less sick).
  - Sources: [NBER w24652](https://www.nber.org/papers/w24652); [WP pdf](https://faculty.wcas.northwestern.edu/noto/research/FN_maintext_May_18_2018.pdf)
- **RCT (G2), Bhargava & Manoli, *AER* 105(11), 2015** [lu]:
  - **35,050** California filers who failed to claim the TY2009 EITC despite an initial notice.
  - Simplifying the notice raised take-up from 0.14 to 0.23. Showing the potential credit amount: a further **+8 pp** (0.23 to 0.31). The original complex notice: **−6 pp**. A longer worksheet: **−4 pp**.
  - Stigma-reduction messages had no effect.
  - The sample had **already filed** a TY2009 return. — [paper](https://www.cmu.edu/dietrich/sds/docs/bhargava/bhargava-aer-2015.pdf)
- **RCTs (G2), Linos, Prohofsky, Ramesh, Rothstein & Unrath, *AEJ: Policy* 14(4), 2022** [lu]:
  - Six pre-registered trials in California (2018–2019), about **1 M** observations, targeting **non-filers**.
  - **No detectable effect** on filing or on EITC claiming, despite relatively high engagement with the websites linked in the messages.
  - Sources: [AEA](https://www.aeaweb.org/doi/10.1257/pol.20200603); [NBER w28086 (eScholarship copy)](https://escholarship.org/uc/item/5bc4b11w)
- Deshpande & Li (2019, *AEJ: Policy* 11(4)): closures of US Social Security field offices reduced disability applications by about 10% and recipients by about 16% nearby, mostly among people with moderately severe conditions and less education. Application costs matter (G3) [lu, abstract]. — [AEA](https://www.aeaweb.org/articles?id=10.1257/pol.20180076)
- Ko & Moffitt (2022, NBER WP 30148) review the take-up literature (a narrative review, not a meta-analysis). They find strong evidence that benefit gains and earnings losses matter, and weaker but notable evidence for administrative barriers, information and stigma, varying by programme [lu, abstract]. — [IDEAS](https://ideas.repec.org/p/nbr/nberwo/30148.html)

### Inferences
- **Actionable levers, ranked by causal support:**
  1. **Assisted or done-for-you application** (RDVDE-type meetings where the claim is filed with the social worker). G2, France, with a sizeable effect: +7 pp on income benefits among attendees.
  2. **Pre-filling and automatic attribution**, using existing data to remove the form (solidarité à la source; CSS auto-attribution). It follows logically from (1) (complexity is the barrier), but has **no French causal estimate yet**.
  3. **Information letters**: mixed or null. Don't count on them.
- **Uncomfortable variable**: all the RCTs find the marginal enrollee is *less* needy. Procedural levers therefore raise take-up more than they cut poverty. The DREES −0.7 pt full-take-up ceiling (déjà lu) is an upper bound that light-touch procedures will not reach. Only **automatic payment** removes the selection.
- **Second-order effect**: the loi Plein emploi and sanctions regime (section 7) push the other way on the same moteur. Chareyron et al. 2021 find that sanction notices raise non-take-up.
- An RCT on solidarité à la source is now hard: it is already universal. The remaining evaluation route is a **discontinuity design on the March 2025 roll-out date**, or on the **July 2026 extension to first claims**. This is an evaluation gap, not a strategy.

### Gaps
- No causal evaluation of solidarité à la source or of the montant net social on take-up or poverty was found (only Cnaf descriptives).
- The published REP 2018 version of Chareyron, Gray & L'Horty was not read; figures come from the authors' March 2017 paper.
- No French study isolating the effect of CSS auto-attribution on the CSS take-up rate was found (the CNLE 80% is a level, not an effect).

---

## 2. Housing benefits: incidence on rents, and poverty effects of the 2017–2021 reforms

### Takeaway
**French quasi-experiments agree that a large share of housing benefits ends up in rents.**
- Fack 2006: **78 cents of rent per € of benefit** for new claimants after the 1990s extension, with at most a small quality gain.
- Grislain-Letrémy & Trevien (BdF WP 886, 2022): the inflationary effect **persists over 2000–2016** and **reaches tenants who do not receive subsidies**. Supply responded mainly for one-room dwellings.

**The poverty indicator does not see this capture.** Monetary poverty is measured before housing costs, so APL counts as income one-for-one. Ines shows APL as the cheapest static lever per poverty point (+5% APL: −0.3 pt for €770 M), yet much of that gain is captured in rents.

**The 2018 RLS-linked APL cut** explains about **0.4 pt of the +0.7 pt** rise in poverty in 2018 (INSEE). That is partly a measurement artefact, because the RLS cut social-housing rents by the corresponding amount. The −€5/month cut of Oct 2017 is among the smaller residual factors.

**No institution has isolated the poverty effect of the 2021 contemporanéisation.**

### Cited Findings
- **Fack (2006), *Labour Economics* 13(6): 747–771** (G3, DiD on the early-1990s extension, Enquêtes Logement 1973–2002, Q1 against Q2 of living standards) [lu, abstract]:
  - One additional euro of housing benefit raised the rent paid by new claimants by **78 cents**. The abstract says the only possible effect on dwellings is "a small increase in housing quality".
  - The companion *Économie et Statistique* 381-382 (2005) gives a range of **50–80%**, and says the comfort gain is far too small to explain the rent rise [lu].
  - Sources: [Labour Economics (IDEAS, hal-00813573)](https://ideas.repec.org/p/hal/journl/hal-00813573.html); [Économie et Statistique 2005 (RePEc)](https://ideas.repec.org/a/prs/ecstat/estat_0336-1454_2005_num_381_1_7207.html); [CEPREMAP docweb 0516](https://www.cepremap.fr/depot/docweb/docweb0516.pdf)
  - The 78% figure and the Q1/Q2 comparison are also described in Grislain-Letrémy & Trevien's literature review [lu].
- **Grislain-Letrémy & Trevien, "The Long-Term Impact of Housing Subsidies on the Rental Sector: the French Example", Banque de France WP #886, Sept 2022** (G3: compares similar agglomerations with higher or lower subsidy zoning; data 1984–2016) [lu]:
  - No significant effect on rents in the 1980s. Housing subsidies **caused rent increases from 1995 to 2016**, strongest in 1995–1999, and constant in magnitude across 2000–2008 and 2009–2016.
  - The rise applies **"even for tenants who do not benefit from subsidies"**.
  - Quantity of private rentals rose; **no quality effect**.
  - Heterogeneity:
    - **3+ room dwellings**: supply inelastic and a lasting rent increase.
    - **1–2 room dwellings**: rents stopped rising significantly after 1995–1999. The number of one-room rentals grew, driven by new buildings and probably by students.
  - Order of magnitude: being in zone II, where monthly subsidies are about €15–40 higher, raises rents by about 5%, i.e. about €20–25 per month.
  - Source: [BdF WP 886](https://www.banque-france.fr/system/files/2023-01/wp886.pdf)
- International, as cited in WP 886 [lu, secondary]:
  - **Gibbons & Manning (2006)**, UK: **60–66%** of housing benefit captured by landlords (1996–97 cuts).
  - **Braakmann & McDonald (2020)**: the 2011 English cuts lowered property prices.
  - **Viren (2013)**, Finland: allowance increases passed into rents.
  - Source: [BdF WP 886](https://www.banque-france.fr/system/files/2023-01/wp886.pdf)
- **Static effect of APL levels (G4)**, from Insee Analyses n°50 (Cornuet & Sicsic, Jan 2020; Ines, 2018 legislation, ERFS 2016 updated to 2018) [lu]:
  - **+5% on the housing benefit schedule**: cost **€770 M**, poverty rate **−0.3 pt**, intensity **+0.2 pt**, **+133,000** recipient households. INSEE gives no mechanism for the intensity rise; my reading is that it lifts near-threshold households out, so the remaining poor are poorer on average.
  - The simulation is explicitly static: no labour-supply or macroeconomic feedback.
  - Source: [INSEE 4293656](https://www.insee.fr/fr/statistiques/4293656)
- **2017–2018 APL cuts** [lu]:
  - Poverty rose **+0.7 pt to 14.8% in 2018**.
  - Treating the RLS rent cut as an income gain instead of a spending cut would reduce the measured rise by **0.4 pt**. The housing-benefit cut tied to the RLS therefore accounts for about **0.4 pt** of the 2018 rise in measured poverty.
  - INSEE attributes the residual **0.3 pt** to weaker earnings growth below the median. Other legislation (the benefit freeze, the −€5/month APL cut from 1 Oct 2017, the PAJE reform) plays a smaller role.
  - Source: [INSEE, "En 2018, les inégalités de niveau de vie augmentent"](https://insee.fr/fr/statistiques/4659174)
- **2021 contemporanéisation** [lu]:
  - Housing aid recipients fell **−8.9%** in 2021 to 6.1 M households (DREES). Total housing aid fell to **€15.6 bn** (−6.6% in current euros, −8.1% in constant euros), mainly because of the reform.
  - INSEE *France, portrait social* 2022 says the reform "n'est pas évaluée ici", because Ines cannot capture within-year income changes. It is therefore **excluded** from the poverty estimate of 2020–2021 measures (net +0.1 pt). The same dossier cites a Cnaf estimate of **€1.1 bn** less housing aid in 2021.
  - INSEE Première 1973 adds only that the reform lowered total housing aid compared with no reform.
  - The Cour des comptes (29 Jan 2025) puts savings at **€1.11 bn in 2021**, at an implementation cost above €100 M. The reform "n'a pas simplifié de manière significative le parcours des usagers", and growing complexity raised the risk of non-take-up.
  - Sources: [DREES MS 2023 fiche 34](https://www.drees.solidarites-sante.gouv.fr/sites/default/files/2023-09/MS2023-Fiche%2034%20-%20Les%20aides%20au%20logement.pdf); [INSEE FPS 2022](https://www.insee.fr/fr/statistiques/6535299); [INSEE IP 1973](https://www.insee.fr/fr/statistiques/fichier/7710966/ip1973.pdf); [Cour des comptes 2025](https://www.ccomptes.fr/fr/publications/la-contemporaneisation-du-versement-des-aides-personnelles-au-logement)
- Earlier note (déjà lu): APL lifts ~2 M people out of poverty (CNLE). Rent ceilings +17% against real rents +35% since 2000. Reforms since 2017 cut nearly €3 bn.

### Inferences
- **Lever and moteur chain:**
  - The *lever* is the APL schedule and its indexation (rent ceilings, forfait charges).
  - The *moteur* on the indicator is the disposable income of poor tenants. The *moteur* on real welfare is housing cost net of APL.
  - Causal evidence (G3) says that in tight segments (3+ rooms) a large share of an APL rise becomes rent within a few years. So the static Ines −0.3 pt per +5% overstates the **real** gain, but **not the measured one**, because rents are not deducted in the poverty indicator.
  - This is the clearest case where an OGSM goal on the monetary rate rewards a lever whose real effect is weaker. A housing-cost-adjusted indicator (poverty after housing costs) would expose it.
- **Symmetric trap**: the 2018 RLS episode shows that a reform can raise measured poverty by ~0.4 pt with little real loss for social-housing tenants, because the rent fell too.
- Incidence evidence implies that APL rises work better where supply is elastic (small units, new construction) or in **social housing**, where rents are regulated and cannot absorb the subsidy. The latter is my inference from regulation, not from a French causal study.
- Grislain-Letrémy & Trevien imply an externality: APL raises rents for **non-recipient** tenants. Part of the static poverty gain is offset by an unmeasured welfare loss for the near-poor.

### Gaps
- No institutional poverty-rate estimate exists for the 2021 contemporanéisation (Ines cannot simulate it). A panel-based DREES or INSEE study would be needed; none was found.
- Fack 2006 Labour Economics full text not read (abstract read; details via ES 2005 and WP 886).
- No French causal study of the incidence of APL in **social** housing was found.

---

## 3. Benefit levels and indexation: microsimulated poverty effect and cost per point

### Takeaway
Ines static microsimulations (G4) give a ranking per euro.

| Lever | Cost | Poverty rate | Intensity | Implied cost per point |
|---|---|---|---|---|
| APL +5% | €770 M | −0.3 pt | +0.2 pt | ~€2.5 bn |
| RSA +5% | €850 M | −0.1 pt | −0.7 pt | ~€8.5 bn |
| Family base (BMAF) +5% | €761 M | −0.1 pt | −0.1 pt | ~€7.6 bn |
| 2019 prime d'activité boost (déjà lu) | €3.9 bn | −0.6 to −0.7 pt | — | ~€6 bn |

Implied costs are my arithmetic, highly sensitive to the rounding of the 0.1 pt figures. **Raising the RSA is the most expensive way to move the rate but the best way to move intensity.**

**Indexation is a lever with known sign:** freezes and under-indexation added +0.2 pt in 2019.

**Middle-class tax cuts raise measured poverty:** indexing income-tax brackets +5% gives **+0.2 pt** in the same model.

The JRC (EUROMOD, G4) gives EU-wide orders of magnitude but **no France figure was retrieved**.

### Cited Findings
- **Insee Analyses n°50 (Cornuet & Sicsic, 23 Jan 2020)**: Ines, legislation 2018, ERFS 2016 updated to 2018. **Static, no behavioural or macro feedback.** Non-take-up is applied, with a 65% take-up rate assumed for newly eligible RSA households. [lu]

| +5% on 1 Jan 2018 | Cost / disposable-income effect | Poverty rate | Intensity | Recipients |
|---|---|---|---|---|
| RSA (montant forfaitaire) | €850 M | −0.1 pt | −0.7 pt | +131,000 households |
| Family benefits (BMAF) | €761 M | −0.1 pt | −0.1 pt | unchanged |
| Housing benefits (schedule) | €770 M | −0.3 pt | +0.2 pt | +133,000 households |
| Income tax brackets | €5,226 M | **+0.2 pt** | 0.0 | −1,055,000 taxable households |

  — [INSEE 4293656](https://www.insee.fr/fr/statistiques/4293656). The income-tax line raises the poverty rate because it raises the median, and with it the threshold, by 0.5%.
- Earlier Ines vintages [lu]:
  - 2017 legislation: +5% RSA = **−0.2 pt for €825 M**, intensity −0.8 pt (+€27/month on an average €539; +135,000 households). — [INSEE Focus 151 (3952160)](https://insee.fr/fr/statistiques/3952160)
  - 2016 legislation: +5% RSA = **−0.1 pt for €754 M**, intensity −0.9 pt. — [INSEE F1806](https://www.insee.fr/fr/statistiques/fichier/version-html/3604001/F1806.pdf)
- **Indexation** [lu]: INSEE and DREES estimate that 2019 measures outside the poverty strategy raised poverty by **0.5 pt**. Freezes and under-indexation of benefits (pensions not evaluated) contributed **0.2 pt**. The rest came from measures that raised the median, mainly the overtime exemption, the CSG cut for retirees and the taxe d'habitation cut (≈0.3 pt by subtraction; not stated as such). — [France Stratégie 2022, p.33](https://solidarites.gouv.fr/sites/solidarite/files/2023-06/fs-2022-rapport-pauvrete-juillet_0.pdf)
- **INSEE *France, portrait social* 2022** (Buresi et al., 30 Nov 2022) [lu]: 2020–2021 measures had a "quasi neutre" net effect of **+0.1 pt** on poverty. **Without the exceptional payments** they would have raised it by **+0.3 pt**. — [INSEE 6535299](https://www.insee.fr/fr/statistiques/6535299)
- **JRC / EUROMOD (G4)**:
  - **Bornukova, Depoortere, Leventi, Manso, Mazzon & Papini, "Reducing AROPE in the EU: combining minimum income, minimum wages, and employment expansion", JRC WP Taxation & Structural Reforms 03/2026 (22 Apr 2026)** [lu, abstract page]:
    - 2024 baseline and 2030 counterfactuals for all member states.
    - The "implementation scenario" lifts **18.5 M** people EU-wide out of AROPE.
    - The "acceleration scenario" (minimum income reaching all poor households) lifts **~55 M** and cuts income poverty to **1.5%**.
    - The combined effect is about **one quarter smaller** than the sum of the separate effects, mainly because employment and wage gains raise the poverty threshold.
    - **37 M (8.2%)** remain in AROPE through deprivation and low work intensity.
    - No France figures on the abstract page.
    - Source: [JRC146407](https://publications.jrc.ec.europa.eu/repository/handle/JRC146407)
  - JRC 09/2022 "The effectiveness of Minimum Income schemes in the EU" (Almeida, De Poli & Hernandez Martin): lifting everyone above the poverty line would cost an **additional 0.95% of EU GDP (€133.3 bn)** [lu, JRC news]. — [JRC130676](https://publications.jrc.ec.europa.eu/repository/handle/JRC130676); [JRC news](https://joint-research-centre.ec.europa.eu/jrc-news-and-updates/reforming-minimum-income-schemes-can-help-address-poverty-eu-2022-09-28_en)
  - The EUROMOD France country report (2020–2023 policies, JRC138016, 2024) documents the RSA simulation and validates the model, but contains no policy simulations [lu]. — [Y14 CR FR](https://euromod-web.jrc.ec.europa.eu/sites/default/files/2024-01/Y14_CR_FR_final.pdf)

### Inferences
- **Actionable levers:**
  - RSA / APL / BMAF amounts.
  - The **indexation rule**: price indexation against median-wage or rent indexation; APL rent ceilings indexed to actual rents.
  - The decision to freeze or not to freeze.
  - All have G4 evidence of sign and size, and none has causal evidence of behavioural offsets in France.
- **Cost per point is not a constant.** It depends on how many households sit just below the threshold. The APL "bargain" (~€2.5 bn per point) partly reflects this near-threshold mass, and section 2 shows it is partly an illusion in real terms. The RSA's high cost per point is the price of reaching the very poor (intensity −0.7 pt).
- **Arithmetic check against the target (my inference):** at ~€6–8 bn per point (prime d'activité and RSA mix), the CNLE's reading of −1.8 M poor (≈ −2.8 pts; déjà lu) would cost about **€17–22 bn/yr static**. That is above the earlier note's rough €10–15 bn. Full take-up (−0.7 pt) would be the cheapest first tranche. Treat all of this as order of magnitude only.
- **Second-order effect confirmed by the JRC:** combining income-raising levers yields less than the sum, because the relative threshold moves. Any trajectory built by adding Ines lever effects overstates the total.

### Gaps
- No **recent** Ines (2024–2026 legislation) simulation of +X% RSA, APL, family benefits or the prime d'activité was found. The latest retrieved is legislation 2018.
- No **EUROMOD France-specific** figures were extracted (JRC 03/2026 and 09/2022 country annexes not opened), and the cost of the JRC 03/2026 acceleration scenario was not read.
- IPP/TAXIPP simulations of benefit revaluations: none found.
- No French causal (G2/G3) estimate of the labour-supply response to RSA level changes was retrieved this session.

---

## 4. Family benefits, childcare and single parents

### Takeaway
- **Family benefits:** strong static effects (déjà lu: −7.4 pts on child poverty, −16.2 pts for single parents with ≥2 children). Their **marginal** poverty yield is low: BMAF +5% gives −0.1 pt for €761 M, because they are largely universal.
- **Childcare subsidies:** the French quasi-experiments find **small** maternal-employment effects. PAJE/CMG 2004 (Givord & Marbot): about +1.1 pp for mothers of 2-year-olds, with substitution from informal to formal care. Local expansion of crèche places (Pora 2020): **no substantial change in parents' labour outcomes**. They are therefore weak short-run poverty levers.
- **Pension-alimentaire intermediation (ARIPA/IFPA):** automatic since 2023, but **no causal evaluation** of its poverty effect.
- **International:**
  - A systematic review (Cooper & Stewart 2021, G1) finds household income **causally** improves child outcomes.
  - The 2021 US expanded Child Tax Credit cut monthly child poverty sharply (15.8% → 11.9% in one month) with no detectable employment drop in quasi-experimental work (G3/G4).

### Cited Findings
- **Givord & Marbot, *Labour Economics* 36 (2015): 99–111** (G3, DiD on the 2004 PAJE reform, which temporarily created different childcare subsidies by birth cohort; exhaustive fiscal data 2005–2008):
  - Significant increase in paid childcare use; a **significant but smaller** effect on maternal participation, highest for mothers of large families; partly substitution of formal for informal care. [lu, abstracts]
  - Effect sizes (Insee Analyses n°18, July 2014, same authors) [lu]: **+1.1 pt** activity rate for mothers whose youngest child is 2; **+1.6 pt** for mothers of two or more children (mostly part-time or part-year); no effect after a first birth; paid childcare use **+1.8 pt**.
  - Sources: [INSEE G2013-04](https://www.insee.fr/en/statistiques/1380941); [RePEc](https://econpapers.repec.org/RePEc:eee:labeco:v:36:y:2015:i:c:p:99-111); [Insee Analyses 18](https://www.insee.fr/fr/statistiques/1521334)
- **Pora (2020), "Keep Working and Spend Less? Collective Childcare and Parental Earnings in France", INSEE working paper G2020-05** (G3, staggered local expansion of subsidised collective childcare, 2007–2015): the expansions did **not** substantially change parents' labour outcomes or take-up of paid parental leave. They mainly crowded out costlier formal childcare (childminders, at-home care) [lu, abstract]. — [INSEE G2020-05](https://www.insee.fr/en/statistiques/4651904)
- **Family benefits, static (G4)**: +5% BMAF → −0.1 pt rate, −0.1 pt intensity, €761 M. — [INSEE Analyses 50](https://www.insee.fr/fr/statistiques/4293656) [lu]
- **2019 prime d'activité boost**: −0.5 pt overall and **−0.9 pt for single-parent families** (DREES estimate cited by the SMIC expert group, Nov 2019, G4). — [Groupe d'experts SMIC 2019](https://www.vie-publique.fr/files/rapport/pdf/272396.pdf) [lu]
- **ARIPA / intermédiation financière des pensions alimentaires (IFPA)** [lu]:
  - Legal basis LFSS 2020 art. 72, extended in steps, and **systematic for all newly set pensions since 1 Jan 2023** (unless both parents refuse).
  - Cnaf cites an estimate that **30–40%** of pensions alimentaires are unpaid or irregular (2016 study).
  - Cnaf *Dossier d'étude* n°233 (2024) evaluates the generalisation phase (fieldwork 2022) with interviews and a telephone survey of **500 parents** (250 receivers, 250 payers). Its summary (L'e-ssentiel n°222) is subtitled "Des effets positifs pour les mères" (psychological relief, material security). Grade **G5**, with no counterfactual and no poverty metric.
  - Sources: [Cnaf DE 233](https://caf.fr/sites/default/files/medias/cnaf/Nous_connaitre/Recherche_et_statistiques/Dossiers_d_etudes/2024_DE_233_Intermediation_financiere_CNAF.pdf); [Cnaf L'Essentiel 222](https://www.caf.fr/sites/default/files/medias/cnaf/Nous_connaitre/Recherche_et_statistiques/Essentiel/222_2024_ESSENTIEL_Intermediation_financi_PA__CNAF.pdf)
  - Pre-filling pensions alimentaires in solidarité à la source is only "à l'étude ou en cours de développement" (Cnaf, Mar 2026) [lu]. — [Cnaf](https://caf.fr/professionnels/presse/publications/solidarite-la-source-un-apres-les-5-enseignements-cles-d-une-reforme-qui-transforme-l-acces-aux)
- **Cooper & Stewart, "Does Household Income Affect Children's Outcomes? A Systematic Review of the Evidence", *Child Indicators Research* (2021; accepted Oct 2020)** (G1: systematic review of RCT, quasi-experimental and fixed-effects studies, OECD countries, 1988–2017) [lu]:
  - Strong support for a **positive causal effect of income** on cognitive, socio-behavioural and health outcomes, especially in low-income households.
  - It also works through maternal mental health, parenting and the home environment.
  - **54** studies met the inclusion criteria; **34** of them show a significant positive effect of income.
  - Sources: [LSE eprint](https://researchonline.lse.ac.uk/id/eprint/107029); [Springer](https://link.springer.com/article/10.1007%2Fs12187-020-09782-0)
- **US 2021 expanded Child Tax Credit** [lu]:
  - Columbia CPSP: monthly child poverty **15.8% (June) → 11.9% (July 2021)**, about **−3 M children**, after the first payment (G4, monthly SPM simulation on the CPS).
  - Ananat, Glasner, Hamilton & Parolin (NBER w29823, Mar 2022; published with Pignatti in *J. Public Econ.* 238, 2024): employment effects **very small, inconsistently signed and statistically insignificant** (G3).
  - Ex-ante simulations, as summarised by the same authors: the 2019 National Academies report suggested a similar child allowance might cut employment by ~150,000 workers.
  - Sources: [CPSP July 2021](https://povertycenter.columbia.edu/sites/default/files/content/Publications/Monthly-Poverty-with-CTC-July-CPSP-2021.pdf); [NBER w29823 (EconPapers)](https://econpapers.repec.org/RePEc:nbr:nberwo:29823); [CPSP discussion paper version](https://povertycenter.columbia.edu/sites/default/files/content/Publications/Child-Tax-Credit-Expansion-on-Employment-CPSP-2021.pdf)
  - **Contested**: Corinth, Stadnicki, Meyer & Wu (2021) predicted that ~1.5 M working parents (2.6%) would leave the labour force [lu, as cited by Ananat et al.]. Most CTC poverty and employment evidence comes from the CPSP team itself.

### Inferences
- **Levers with causal support for child poverty:** cash targeted on poor families with children (G1 on child outcomes; G4 on poverty). Universal family benefits are poorly targeted at the margin (−0.1 pt per €761 M). A **targeted** child supplement, e.g. for single parents or within the RSA/prime d'activité, beats a BMAF increase per euro. This is inferred from the static targeting evidence; no French simulation of a targeted child supplement was found.
- **Childcare** is a weak *short-run* poverty lever in France, with small or null maternal-employment effects (G3). Its case rests on child development and long-run effects (Heckman, déjà lu), not on the 2030 poverty rate.
- ARIPA is an actionable procedural lever (automatic intermediation, recovery). Its moteur is the share of pensions actually paid. It is **unevaluated causally**, so it should be kept but flagged.

### Gaps
- No French causal estimate of family-benefit levels on child poverty or maternal employment after 2015. The CAF's 2015 modulation of allocations familiales by income is a natural experiment, but no evaluation was retrieved.
- ARIPA: no evaluation with a poverty metric or a counterfactual.
- No French evaluation of the 2018 Strategy's increase of the CMG for single parents was found.

---

## 5. Minimum wage against prime d'activité as poverty levers

### Takeaway
**France (G4):** the Groupe d'experts SMIC report of **28 Nov 2019** compared, at constant take-up, the 2019 +€90 prime d'activité bonus with SMIC coups de pouce (DG Trésor simulations).
- A coup de pouce delivering +€100 net (+6.95%) would have left poverty **0.2 pt higher** than the prime d'activité reform.
- Matching the prime d'activité's poverty effect required a **+12.22%** SMIC rise at **1.8×** the budget cost.
- Only **17–19%** of employees paid under 1.1 SMIC are in poor households.

**US (G3):** Dube (2019, *AEJ: Applied*) estimates long-run non-elderly poverty elasticities to the minimum wage of **−0.22 to −0.46**.

These conflict only in appearance. The SMIC is at 62.5% of the median (déjà lu), well above the US range, and the French simulation is static (no employment loss), which **flatters** the SMIC rather than penalising it.

### Cited Findings
- **Groupe d'experts SMIC, report of 28 Nov 2019** [lu], chapter VI; static simulations at constant take-up:
  - The 2019 prime d'activité reform lowers the poverty rate by **0.5 pt** (DREES), and by **0.9 pt for single-parent families**. Earlier INSEE/France Stratégie figures were 0.6–0.7 pt (déjà lu).
  - Share of poor households among prime d'activité recipients: **27% → 19%** after the reform (INSEE). Among employees paid under 1.1 SMIC per hour, **17%** belong to a poor household under 2019 legislation and **19%** in 2018 (annex 6).
  - Scenarios (DG Trésor), each in addition to the legal revaluation:

    | Coup de pouce | Net wage gain (single worker at SMIC) | Disposable-income gain |
    |---|---|---|
    | +6.95% | +€100 | +€61 |
    | +12.22% | +€164 | +€100 |
    | +3.90% | +€63 | +€39 |
    | +7.70% | +€109 | +€67 |

  - The +6.95% coup de pouce "aurait conduit à un taux de pauvreté supérieur de +0,2 point" compared with the prime d'activité reform.
  - Only the **12.22%** scenario cuts poverty as much as the prime d'activité, at **1.8×** its budget cost. At equal budget (**+7.7%**), the impact is "bien moindre".
  - Why: SMIC gains spread to all households with a worker below 1.7 SMIC. **Over 30% of winning households are in the top four deciles**, because of partners' incomes.
  - Caveat: the results are "obtenus dans un cadre statique, ne tiennent pas compte des effets potentiellement défavorables sur l'emploi", so they understate the SMIC's poverty cost if jobs are lost.
  - Source: [Groupe d'experts SMIC, rapport 2019 (vie-publique 272396)](https://www.vie-publique.fr/files/rapport/pdf/272396.pdf)
- Earlier reports [lu]:
  - The 2017 and 2018 reports, as summarised in the 2019 report (encadré VI.2): in households with a worker, poverty mainly results from low hours worked (part-time, interruptions during the year) rather than from the hourly wage. — [Groupe d'experts SMIC 2019](https://www.vie-publique.fr/files/rapport/pdf/272396.pdf)
  - 2016 report (5 Dec 2016): a prime d'activité revaluation is better targeted on families with a single earner, while a SMIC rise benefits dual-earner couples more. — [SMIC report 2016](https://www.strategie-plan.gouv.fr/files/2024-12/smic_rapport_2016%20%281%29.pdf)
- 2025 report (déjà lu): no coup de pouce; cites Spain's 2019 minimum-wage increase as reducing poverty and several US studies with no lasting poverty effect.
- **Dube, "Minimum Wages and the Distribution of Family Incomes", *AEJ: Applied* 11(4), 2019: 268–304** (G3, US state panel 1984–2013, CPS) [lu, abstracts]:
  - Long-run (3+ years) elasticity of the **non-elderly poverty rate** to the minimum wage: **−0.220 to −0.459** across specifications.
  - Elasticities of the 10th and 15th family-income quantiles: **0.152 to 0.430**.
  - The IZA 2017 draft reported −0.22 to −0.55.
  - Sources: [AEA](https://www.aeaweb.org/doi/10.1257/app.20170085); [IZA DP 10572](https://docs.iza.org/dp10572.pdf)
- Card & Krueger (1994), Cengiz et al. (2019), Neumark & Shirley (2022), Kramarz & Philippon (2001): already covered in note 6 (their status is set there). Not redone.
- The main dissent to Dube's poverty result [lu, abstracts]:
  - Neumark & Wascher (2002, *Economic Inquiry* 40(3)): minimum wages raise both exits from and entries into poverty; the entry effect is somewhat larger but the difference is not significant. They read it as redistribution among low-income families. — [IDEAS](https://ideas.repec.org/a/oup/ecinqu/v40y2002i3p315-333.html)
  - Neumark, Schweitzer & Wascher (2005, *J. Human Resources* 40(4)): minimum wages tend to raise the share of families below or near the poverty line. — [IDEAS](https://ideas.repec.org/a/uwp/jhriss/v40y2005i4p867-894.html)
  - MaCurdy (2015, *JPE* 123(2)): if costs pass to consumers through prices, the implicit tax is "more regressive than a typical state sales tax", while earnings gains are spread nearly evenly across the income distribution. — [IDEAS](https://ideas.repec.org/a/ucp/jpolec/doi10.1086-679626.html)

### Inferences
- **As an actionable poverty lever, the prime d'activité (bonus amount, phase-out) dominates a SMIC coup de pouce per public euro in France**, on G4 evidence. The SMIC's relevant moteur, the hourly wage, is weakly linked to household poverty (17–19% of employees under 1.1 SMIC are poor).
- Dube's US elasticity does **not** transfer. US minimum wages sat far below 60% of the median, US poverty is measured on an absolute threshold, and the US lacks a prime d'activité that already tops up low earners. With the SMIC at 62.5% of the median, the French employment risk is in the region where even Cengiz et al. have no data (déjà lu).
- **Hidden cost of the prime d'activité lever:** it creates the 75–80% effective marginal tax rates between 1.2 and 2 SMIC flagged by the 2025 expert group (déjà lu). It is also weak on intensity (19% of spending reaches D1; déjà lu). Static superiority on the rate does not mean superiority on intensity or on wage progression.

### Gaps
- No **French causal** (G2/G3) estimate of SMIC changes on household poverty was found. The Spanish 2019 study cited in the 2025 report was not opened.
- No post-2019 Ines simulation of SMIC against prime d'activité at current parameters was found.
- The 2018 SMIC report itself could not be opened (its findings are taken from the 2019 report's summary).

---

## 6. Taxation: wealth/inheritance taxes as funding, and distributional effects of 2017–2022 reforms

### Takeaway
**No study found shows a causal effect of wealth or inheritance taxation on poverty.** These are **funding** levers; their poverty effect runs only through the transfers they finance.

The only robust tax→poverty mechanism in the French evidence runs the "wrong" way. **Cutting taxes for the middle raises the median, and so raises measured poverty:**
- Income-tax brackets +5% → **+0.2 pt** (Ines, G4).
- 2019 median-raising measures → about **+0.3 pt** (the 0.5 pt total of non-strategy 2019 measures minus 0.2 pt from freezes; France Stratégie 2022).

The IPP's evaluation of 2017–2022 measures finds an average **+1.9%** living-standard gain, losses for the unemployed (−1.1%) and about 24% losers. The DG Trésor "counter-evaluation" was **not retrieved**; IPP attributes the gap with the Trésor to scope.

### Cited Findings
- Ines +5% on income-tax brackets: disposable income +€5.2 bn, poverty rate **+0.2 pt**, about 1.06 M fewer taxable households. — [INSEE Analyses 50](https://www.insee.fr/fr/statistiques/4293656) [lu]
- **IPP Note n°81 (March 2022), "Effets redistributifs des mesures socio-fiscales 2017-2022"** (Dutronc-Postel, Fabre, Lallemand, Loisel & Puschnig; G4, TAXIPP, measures decided during the term) [lu (IPP publication page; PDFs no longer online)]:
  - Average living standard **+1.9%**, mainly from lower compulsory levies.
  - By status: employed **+2.6%**, pensioners **+0.6%**, unemployed **−1.1%**. About **24%** losers against **67%** winners.
  - Poorest 5% **+0.8%**; richest 1% **+3.3%**, partly from the ISF→IFI switch and the PFU.
  - The gap with the DG Trésor comes mainly from **scope**: the Trésor counts measures that took effect during the term, while IPP counts measures *decided* during it.
  - Source: [IPP Note 81](https://www.ipp.eu/en/publication/redistributive-effects-of-the-socio-fiscal-measures-implemented-during-the-2017-2022-five-year-term-aimed-at-households/)
- Funding argument (déjà lu): CNLE cites CAE 2021 "Repenser l'héritage": 60% of wealth inherited in 2021 against 35% in the 1970s. This is a funding rationale, not poverty evidence.

### Inferences
- For an OGSM **lever** list, taxation enters in two ways:
  - (a) as a **funding source**, with no causal poverty effect of its own;
  - (b) as a **threshold mover**: tax cuts concentrated above the median mechanically raise the relative rate (G4).
- Point (b) is an uncomfortable second-order effect. A government can worsen the poverty KPI with no poor household losing a euro, which reinforces the earlier recommendation to pair the relative rate with an anchored measure.
- Who disputes: no source found disputing (b); it is arithmetic. On (a), the incidence and behavioural response of wealth and inheritance taxes (avoidance, mobility) is contested. It was not researched here: it belongs to funding, not to poverty levers.

### Gaps
- The DG Trésor counter-evaluation of 2017–2022 measures (RESF 2022) was not retrieved.
- No causal study linking wealth or inheritance taxation to poverty outcomes was found, and none is likely to exist.

---

## 7. Gaps closed from the earlier research: 2030 target text, loi Plein emploi, EUROMOD, CAE, Cour des comptes RSA

### Takeaway
- **The 2030 target is verified in primary EU documents.** France's national target is **−1,100 thousand people in AROPE**, listed in Annex 1 of the Joint Employment Report proposal COM(2025) 958 (Council doc 15277/25 ADD 1, 27 Nov 2025). The SPC's 2024 country profile (Council doc 14329/24 ADD 3) adds the **−300,000 children in AROPE** sub-target and states that progress is monitored on EU-SILC with **base year 2019**. Both are AROPE targets. The CNLE "monetary poverty" reading is therefore a national gloss, not the registered indicator.
- **The government's June 2025 written answer** on the poverty target restates no quantified objective.
- **Loi Plein emploi:** the DARES scientific committee's interim report (Dec 2025) contains **no poverty or take-up results yet**, only the design. The IPP/DARES evaluation of the experimental territories (June 2026) finds no significant net employment effect.
- **Cour des comptes RSA (Jan 2022):** the RSA protects from "très grande pauvreté" but does not by itself lift people out of poverty. Only **34%** of a cohort have left the RSA and are in work seven years after entry, and non-take-up is put at **~30%** on a 2011 estimate never revised.
- **CAE:** no dedicated poverty note since Note 41 (2017, merge RSA and prime d'activité).

### Cited Findings
- **Council of the EU, doc. 15277/25 ADD 1, 27 Nov 2025, transmitting COM(2025) 958 annex (Joint Employment Report 2026 proposal), Annex 1 "Grands objectifs de l'UE et objectifs nationaux par État membre pour 2030"** [lu]:
  - **FR: employment 78.0%, adult learning 65.0%, poverty reduction −1,100 (AROPE, thousands).**
  - EU headline: −15,000. All member states together: −15,600.
  - Footnotes show that other countries chose other indicators, e.g. DE −1.2 M in very low work intensity with a 2020 baseline, and MT −3.1 pts in the AROPE rate. **France's target has no footnote**, so it is a plain AROPE-level target.
  - Source: [Council ST-15277-2025-ADD-1 (FR)](https://data.consilium.europa.eu/doc/document/ST-15277-2025-ADD-1/fr/pdf)
- **SPC Annual Report 2024, Annex 1 country profiles (Council doc 14329/24 ADD 3, 10 Oct 2024)**, France (p.68) [lu]: "Reduce the total population at risk of poverty or social exclusion (AROPE) by 1,100,000 by 2030, and of children at risk of poverty or social exclusion by 300,000". Progress is monitored on EU-SILC with base year 2019 and target year 2030. — [Council ST-14329-2024-ADD-3](https://data.consilium.europa.eu/doc/document/ST-14329-2024-ADD-3/en/pdf)
- EU headline target: at least **−15 M AROPE by 2030**, of which at least 5 M children; Eurostat tracks it from 2019 [lu]. — [Eurostat SDG 1](https://ec.europa.eu/eurostat/statistics-explained/index.php/SDG_1_-_No_poverty)
- **AN written question n°5603** (E. Duplessy, 1 Apr 2025) [lu]:
  - It asks whether the government will set a poverty-reduction target, recalling the 2008 target of 7.8 M → 5.2 M poor.
  - **Answer, 24 Jun 2025**: cites 14.4% in 2022 and the Pacte des solidarités running to 2027 with a mid-term review. **No quantified target is restated.**
  - Source: [AN QE 5603](https://www.assemblee-nationale.fr/dyn/17/questions/QANR5L17QE5603)
- **DARES, "Rapport intermédiaire du comité scientifique d'évaluation de la loi pour le plein emploi", Dec 2025** (chair François Fontaine) [lu]:
  - Automatic registration of RSA, CEJ/PACEA and Cap emploi publics at France Travail from 1 Jan 2025.
  - **Decree of 30 May 2025**: graduated sanctions from 1 Jun 2025, replacing systematic deregistration with progressive, reversible suspension-remobilisation.
  - The committee flags risks of lower wages, more precarious jobs and involuntary part-time work, and an impact on eligibility for and take-up of minima. It calls the net effect on shifts to minima or disability benefits "ambigu". It plans to measure take-up and inequality.
  - **No poverty or take-up results in the interim report.**
  - Source: [vie-publique rapport 301326](https://www.vie-publique.fr/files/rapport/pdf/301326.pdf)
- **IPP/DARES evaluation of the reinforced RSA support (synthesis of IPP report n°68, June 2026)** [lu]: "ne permet pas de mettre en évidence d'effet net significatif sur l'emploi". Participants' employment gains (two-thirds of the durable-employment effect via contrats aidés) are offset by spillovers on other RSA recipients in the same area. The experiment ran "à droit constant", without the 2025 sanctions regime. — [Synthèse DARES-IPP](https://www.ipp.eu/wp-content/uploads/2026/07/Synthese_Rapport_IPP_evaluation_accompagnement_renove_bRSA-1.pdf)
- OFCE blog (M. Dauvin, 11 Feb 2025): the RSA reform could move the ILO unemployment rate by **−0.1 to +0.9 pt**. This is a measurement effect: +0.9 pt if the 320,000 RSA recipients in the unemployment "halo" are counted as unemployed, −0.1 pt if they report work [lu]. — [OFCE blog](https://www.ofce.sciences-po.fr/blog2024/fr/2025/20250211_MD/02112025_MD.fr.pdf)
- **Cour des comptes, "Le revenu de solidarité active", 13 Jan 2022** (public-policy evaluation, national work plus 9 départements; grade G5, descriptive) [lu, synthesis]:
  - The RSA protects its recipients from "très grande pauvreté" (16% live below 40% of the median, against 46% below 50%), but its amount (€565 for a single person, April 2021) is below the poverty line, so it does not by itself lift them out of poverty.
  - It has removed inactivity traps.
  - Seven years after entry, **34%** of a cohort have left the RSA and are in work, only a third of them stably.
  - Monthly return to employment in 2019: **3.9%** for recipients against **8.2%** for job seekers on average.
  - Non-take-up: the last precise study (2011) put it at **30%**, and nothing since has revised it. Only **50%** of recipients oriented to a social pathway have a contrat d'engagements réciproques, and only **20%** have one in force.
  - **17 recommendations**, including systematic training or employment pathways.
  - Source: [Cour des comptes, synthèse](https://www.ccomptes.fr/system/files/2022-01/20220113-RSA-synthese.pdf)
- **CAE** [lu]:
  - Note n°41 (Apr 2017, Bargain, Carcillo, Lehmann & L'Horty) recommends merging the RSA and prime d'activité into a single means-tested basic income and automating payments, and stresses non-take-up (only a third of eligible households drew RSA activité before 2016).
  - Note n°91 (June 2026, Bozio & Wasmer) says the prime d'activité's phase-out raises marginal rates around the SMIC and calls for a revision of low-wage support centred on return to work, subject to a distributional analysis.
  - No 2024–2026 CAE note dedicated to poverty levers was found.
  - Sources: [CAE note 41](https://cae-eco.fr/static/pdf/cae-note041v3.pdf); [CAE note 91](https://cae-eco.fr/static/pdf/CAE091_Strategie-emploi-salaires_260623.pdf)

### Inferences
- **The OGSM goal should be read against AROPE −1.1 M (and −300,000 children) vs 2019** if it claims alignment with France's EU commitment. On Eurostat data (déjà lu), France is at **+2.15 M** against 2019, so the gap is about 3.25 M. The monetary-poverty reading (CNLE) is defensible nationally but is not what France registered.
- **Synthesis: levers retained, by causal grade.** The table keeps contested levers. "Effect" means the effect on the moteur or on poverty.

| Levier actionnable (instrument) | Moteur | Best evidence (grade) | Effect | Disputed by / caveat |
|---|---|---|---|---|
| Assisted application at CAF (RDVDE-type) | Take-up | Castell et al., FR (G2) | +7 pp income-benefit take-up among attendees | Poorest attend least (same study) |
| Pre-filled declarations / automatic attribution (solidarité à la source, CSS auto) | Take-up | Cnaf descriptives (G5); logic from G2 | 10,500 new prime d'activité recipients from a 100k mailing (no counterfactual) | Error and recovery risks (Sénat; déjà lu) |
| Information letters / nudges | Take-up | F&N 2019 (G2) +5 pp; Linos 2022 (G2) null | Mixed | Null for non-filers |
| Full take-up (ceiling) | Poverty | DREES (G4; déjà lu) | −0.7 pt | Upper bound |
| RSA amount +5% | Poverty, intensity | Ines (G4) | −0.1 pt / −0.7 pt intensity; €850 M | Work incentives (no French G2/G3 found) |
| APL schedule +5% | Poverty (measured) | Ines (G4) | −0.3 pt; €770 M | **Rent capture 50–80%** (Fack, G3); spillover to non-recipients (Grislain-Letrémy & Trevien, G3) |
| Indexation rule / no freeze | Benefit level relative to median | France Stratégie / INSEE-DREES (G4) | Freeze ≈ +0.2 pt (2019) | Budget |
| Prime d'activité bonus | Poverty | INSEE/DREES (G4) | −0.5 to −0.7 pt per €3.9 bn | EMTR 75–80% (SMIC group 2025); weak on intensity; CAE 91 says its phase-out raises marginal rates |
| SMIC coup de pouce | Poverty | SMIC group 2019 (G4); Dube 2019 US (G3) | +6.95% does 0.2 pt less than the prime d'activité; equal effect needs 1.8× cost | Dube's US elasticity −0.22/−0.46; Neumark et al. dissent; French employment risk at 62.5% of median |
| Family base (BMAF) +5% | Child poverty | Ines (G4) | −0.1 pt; €761 M | Weak targeting at the margin |
| Child cash (international) | Child poverty, child outcomes | Cooper & Stewart (G1); CTC 2021 (G3/G4) | CTC: monthly child poverty 15.8 → 11.9% | Ex-ante job-loss simulations; evidence concentrated in one research team |
| Childcare subsidy (CMG) / crèche places | Maternal employment | Givord & Marbot (G3); Pora (G3) | ~+1 pp / null | Weak short-run poverty lever |
| ARIPA automatic intermediation | Pensions actually paid | Cnaf survey (G5) | Not measured | Unevaluated |
| Middle-class tax cuts | Threshold | Ines (G4) | +0.2 pt per +5% on brackets | Arithmetic of relative threshold |
| RSA conditionality (loi Plein emploi) | Employment, take-up | IPP/DARES (G3) | Employment n.s. (participant gains offset by spillovers); poverty not measured | CNLE; Chareyron et al. 2021 (sanction notices raise non-take-up) |

### Gaps
- France's own submission letter for the 2030 target was not found; the target and 2019 base come from the SPC and JER documents.
- **EUROMOD France figures** (JRC 03/2026 and 09/2022 country tables) were not extracted.
- No DREES or DARES estimate yet of the **poverty or take-up** effect of the loi Plein emploi; the final committee report is pending.
- The full Cour des comptes RSA report was not read; figures come from its official synthesis.
