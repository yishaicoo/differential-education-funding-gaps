# Differential Education Funding Gaps

Does Israel's differential education budget close the achievement gap between the center and the periphery?

Author: Yishai Coorsh · December 2026

The full article, with all charts (Hebrew, PDF): [מאמר_מסכם_פערי_חינוך.pdf](%D7%9E%D7%90%D7%9E%D7%A8_%D7%9E%D7%A1%D7%9B%D7%9D_%D7%A4%D7%A2%D7%A8%D7%99_%D7%97%D7%99%D7%A0%D7%95%D7%9A.pdf)

## Abstract

Israel funds education differentially: a student in a peripheral local authority receives more money than a student in the center. This study asks whether the extra money turns into achievement. It uses Ministry of Education data ("Educational Picture" and the authorities' budget report) for 243 local authorities in 2014–2024, Meitzav test scores, and the RAMA school climate survey.

The main finding: **the periphery gets more, but still achieves less.** At the median, a student in a peripheral authority is funded with about ₪26,400 a year, against about ₪20,700 in the center. Yet the matriculation (bagrut) eligibility rate in the periphery is 13% lower, and the rate of bagrut with excellence is less than half. Over the decade the gap in basic bagrut eligibility narrowed (from 7 to 2 percentage points), but the gap at the top levels, 5-unit math and bagrut with excellence, **widened**.

The link between budget and success exists but is weak (r = 0.18): an extra ₪10,000 per student goes with about 5 more percentage points of bagrut eligibility, and the budget explains only about 3% of the variation between authorities. In the center there is no significant link at all. School climate does not explain the gap either: in the periphery, the only climate measure clearly linked to success is **parents' partnership in the school**.

## Research questions and answers

### Main question: does differential funding narrow the achievement gap between the center and the periphery?

Only at the basic level. Peripheral students are funded 14%–28% more than students in the center, and the gap in basic bagrut eligibility fell to about 2 percentage points. At the top levels the gap widened, and the center still leads on every measure. The extra money helps bring more students to a bagrut, but not enough to close the gap in the quality of achievement.

### Sub-question 1: how large is the gap, and how has it changed?

- The periphery trails the center on all four bagrut measures: eligibility 72.8% vs. 82.5% (13% gap), English units 3.9 vs. 4.3 (9%), math index (42%), bagrut with excellence 4.6% vs. 10.8% (×2.3).
- The basic eligibility gap fell from 7 pp (2015–2016) to 2.2 pp (2024). The excellence gap rose from 3.6 pp (2014) to 7.9 pp (2024), and the math gap from 0.36 to 0.52.
- Meitzav gaps (2008–2019) are small, 2%–6% in favor of the center. Arabic is the exception, higher in the periphery, where many authorities are Arab. So the gap opens mainly at the later, advanced stages.

### Sub-question 2: is there a link between budget per student and success?

- Across all authorities and years (n = 2,298): r = 0.18, p < 0.001. About +5 pp of bagrut eligibility per ₪10,000 per student.
- By periphery group: mid-range authorities r = 0.30 (≈ +8 pp per ₪10,000), periphery r = 0.17 (≈ +4 pp), center r = 0.05, not significant.

### Sub-question 3: is school climate linked to success?

- In the periphery and in low socio-economic authorities, the only significant measure is parents' partnership in the school (r ≈ 0.45–0.49).
- In the center and in the strong clusters, most climate measures correlate **negatively** with bagrut eligibility (up to |r| = 0.87, but only 12 central authorities). This most likely reflects differences in how populations answer the survey, not harm from a good climate.
- The radar charts show the absolute strength of significant correlations (p ≤ 0.05); the direction is given in the article.

## Key findings

| Measure | Value | Chart |
|---|---|---|
| Budget per student, periphery vs. center (median) | ₪26,400 vs. ₪20,700 | 1_1 |
| Extra funding for the periphery (median gap) | 28% (2018) → 14% (2024) | 1_1 |
| Bagrut eligibility, periphery vs. center (median) | 72.8% vs. 82.5% | 1_2 |
| Bagrut with excellence, center vs. periphery | ×2.3 | 1_2 |
| Basic eligibility gap over time | 7 pp → 2.2 pp | 1_4 |
| Excellence gap over time | 3.6 pp → 7.9 pp | 1_4 |
| Meitzav gaps (Hebrew / math / English) | 2% / 5% / 6% | 1_3 |
| Correlation: budget per student vs. bagrut eligibility | r = 0.18 | 2_1 |
| Same, in the center | r = 0.05 (n.s.) | 2_2 |
| Parents' partnership vs. eligibility, periphery | r = 0.49 | 3_1 |

## Definitions

- **Budget per student** (`cost_per`): the authority's total salary and payments budget divided by the number of students in schools plus children in kindergartens.
- **Periphery group** (`periphrailty_group`), from the CBS periphery index: `גבוה` = peripheral (clusters 1–3, 76 authorities), `בינוני` = middle (4–7, 138), `נמוך` = center (8–10, 29).
- **Socio-economic group** (`socio_group`), from the CBS socio-economic cluster: `נמוך` = 1–3, `בינוני` = 4–7, `גבוה` = 8–10.
- **Weighted group** (`group`): K-Means with 5 clusters on the socio-economic cluster and the periphery index together.
- **Math index**: 4 × share eligible for 4 units + 5 × share eligible for 5 units. **English index**: average units (3, 4 or 5).

## Folder structure

```
data/                                   Raw files from the Ministry of Education, RAMA and CBS
data/clean/data.csv                     Clean data: one row per authority and year (2014–2024)
data/clean/mizav.csv                    Meitzav scores by authority and year (2008–2019)
data/clean/sviva.csv                    RAMA school climate survey by authority (2018–2019)
Clean_Data.py                           Builds the three clean files from the raw data
differential-education-funding-gaps.ipynb   The analysis and all charts, one section per question
plots/                                  Charts: <section>_<chart>.png
מאמר_מסכם_פערי_חינוך.pdf                The summary article (Hebrew)
```

## Reproducing

1. Run `python Clean_Data.py` from the repository root to rebuild `data/clean/`.
2. Run `differential-education-funding-gaps.ipynb` from the repository root. It reads `./data/clean/` and saves the charts to `./plots/`.

Required libraries: pandas, numpy, scipy, matplotlib, seaborn, scikit-learn, python-calamine (for reading the Excel files).

## Data sources

- Ministry of Education: "תמונה חינוכית – רשותי" (achievements) and "דו״ח תקציב – רשויות" (budget)
- RAMA: Meitzav scores and the school climate survey
- Central Bureau of Statistics: periphery index and socio-economic clusters
