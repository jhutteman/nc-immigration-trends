# Immigration and Demographic Change in North Carolina, 2012–2023

An analysis of how North Carolina's foreign-born population, education levels and employment changed
from 2012 to 2023, using American Community Survey data, Random Forest, PCA and clustering.

This was the final project for **DTSC 4301/4302: Data Science for Social Good A & B**, the
two-semester senior capstone at the University of North Carolina at Charlotte (2025). The paper, *Immigration and Urban Transformation: Demographic Change and Social Progress in
U.S. Cities*, is in [`paper/`](paper/).

![North Carolina's foreign-born population, 2012–2023](figures/fig01_foreign_born_population.png)

## Key findings

- **North Carolina's foreign-born population grew by a third**, from 748,072 (7.7% of residents) in
  2012 to 995,127 (9.2%) in 2023. The largest one-year increase was from 2022 to 2023 (about 78,000).
- **Latin America is the largest region of birth** for the state's immigrants (52% in 2023), while the
  shares born in Asia (23.9% to 26.5%) and Africa (6.2% to 8.6%) grew.
- **Education levels rose statewide.** Among all adults 25+, the share with a bachelor's degree went
  from 18.0% to 23.0% and with a graduate degree from 9.3% to 13.8%, while the share without a high
  school diploma fell from 14.8% to 9.4%.
- **Years group into three consecutive periods** (2012–2014, 2015–2018 and 2019–2023) when clustered
  by education and region of birth, with a silhouette score of 0.62.
- **Education indicators track the employment rate closely**, but with only 11 years of data the
  Random Forest results should be read as exploratory (see below).

| Analysis | Result |
|---|---|
| Random Forest, education indicators → employment rate | Test R² = 0.89 (leave-one-out R² = 0.63) |
| Random Forest, region of birth → employment rate | Test R² = 0.63 (leave-one-out R² = 0.40) |
| PCA | First two components explain 75% of the variance |
| K-Means (k = 3) | Silhouette score = 0.62 |
| DBSCAN (eps = 1.2) | Every year labeled as noise; no clusters found |

## Repository structure

```
├── data/
│   ├── raw/                      # Original ACS downloads, one per year
│   └── acs_nc_2012_2023.csv      # Combined data used by the notebook
├── figures/                      # Figures saved by the notebook
├── notebooks/
│   └── immigration_analysis.ipynb
├── paper/                        # Final paper (PDF)
├── scripts/
│   └── make_dataset.py           # Combines the raw files into acs_nc_2012_2023.csv
└── requirements.txt
```

## How to run it

1. **Create a virtual environment** with [uv](https://docs.astral.sh/uv/) (tested with Python 3.12):
   ```
   uv venv --python 3.12
   ```
2. **Activate it.** On Windows (PowerShell):
   ```
   .venv\Scripts\activate
   ```
   On macOS or Linux:
   ```
   source .venv/bin/activate
   ```
3. **Install the requirements:**
   ```
   uv pip install -r requirements.txt
   ```
4. **(Optional) Rebuild the dataset** from the raw files:
   ```
   python scripts/make_dataset.py
   ```
5. **Run the notebook.** Open `notebooks/immigration_analysis.ipynb` and run all cells. The figures are
   saved to `figures/`.

## Data

- **[American Community Survey (ACS) 1-year estimates](https://www.census.gov/programs-surveys/acs),
  table S0201: Selected Population Profile**, U.S. Census Bureau, downloaded from
  [data.census.gov](https://data.census.gov). Geography: North Carolina, total population, one file
  per year from 2012 to 2023. See [`data/README.md`](data/README.md) for the files and columns.

Two things are important for reading the results:

- **Only some measures describe immigrants.** The foreign-born count and region of birth are about
  immigrants. School enrollment, educational attainment and employment describe **all** North
  Carolina residents, immigrants and U.S.-born alike.
- **There's no 2020 data.** The Census Bureau didn't release standard 1-year estimates for 2020
  because the pandemic disrupted data collection.

## Methods

- Combined 11 yearly ACS tables into one dataset, standardizing labels that changed between years.
- Plotted trends in the foreign-born population, school enrollment, educational attainment,
  employment and region of birth.
- Trained Random Forest models to see which education and region-of-birth indicators track the
  employment rate, checked with leave-one-out cross-validation.
- Described each year by four education indicators and six region-of-birth shares, reduced them with
  PCA, and grouped the years with K-Means and DBSCAN, choosing k with the elbow method and silhouette
  scores.

## Limitations

- **Small sample:** there are only 11 data points, one per year, so the models and clusters are
  exploratory. Most indicators change steadily over time, so the clusters largely reflect time periods
  and the Random Forest largely picks up the shared trend.
- **State-level averages:** the data can't separate immigrants' education or employment from other
  residents', and it can't show variation within the state.
- **Survey estimates:** ACS figures have margins of error (included in the data), and some year-to-year
  changes are within them.

## Notes on reproducing the paper

The code was originally written in [Hex](https://hex.tech), a cloud-based data notebook platform, and
has been rebuilt to run locally from the original Census downloads. Rerunning it showed several places
where the paper doesn't match the data or the code's output:

- **Who the data describes:** the paper presents the education, enrollment and employment trends as
  immigrant outcomes, but the data covers all North Carolina residents. Figure 1 in the paper is also
  labeled as the U.S. foreign-born population, but it shows North Carolina.
- **2023 foreign-born figure:** the original code used the row "Population born outside the United
  States". In 2023 the Census Bureau changed that row to also count U.S. citizens born abroad, so it
  jumps to 1,159,253 while the foreign-born count is 995,127. That's why the paper reports 1.15 million
  and 10.5% for 2023. This version uses the foreign-born count, giving 995,127 and 9.2%.
- **Clusters:** the paper describes pre-pandemic (2012–2019), pandemic (2020–2021) and post-pandemic
  (2022–2023) clusters, and says DBSCAN highlighted outlier years around COVID-19. The code's actual
  clusters are 2012–2014, 2015–2018 and 2019–2023, 2020 isn't in the data, and DBSCAN labels every year
  as noise.
- **School enrollment:** the paper says elementary enrollment was around 30% and high school around
  27%. The data shows about 40–41% and 20–22%.
- **Silhouette score:** 0.62 here vs. "approximately 0.63" in the paper, which matches.
- **Removed exploratory code:** the original notebook also ran agglomerative clustering, a Gaussian
  mixture model, t-SNE and a pair plot. Their results weren't used or reported, and t-SNE isn't
  meaningful with 11 points, so they were removed. Earlier drafts that used 2012 business-owner data
  weren't part of the final analysis and aren't included.

## Authors

Jonathan Hutteman, Elu Gebre, Kenny Shibu and Mahader Zeru
