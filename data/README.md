# Data

All data used in the analysis is included in this folder.

| File | Description |
|---|---|
| `raw/acs_s0201_nc_YYYY.xlsx` | Original downloads from the Census Bureau, one per year (2012–2019, 2021–2023). Renamed from the default `ACSSPP1YYYYY.S0201-...xlsx` names but otherwise unchanged. |
| `acs_nc_2012_2023.csv` | All years combined into one table. Created by `scripts/make_dataset.py`. |

## Source

U.S. Census Bureau, **American Community Survey 1-year estimates, table S0201: Selected Population
Profile in the United States**. Geography: North Carolina. Population group: Total population.

To download a year yourself, search for `S0201` at https://data.census.gov, choose the ACS 1-year
estimates for that year, set the geography to **North Carolina**, and export to Excel.

There is no 2020 file. The Census Bureau didn't release standard 1-year estimates for 2020 because the
pandemic disrupted data collection.

## Combined file columns

| Column | Description |
|---|---|
| `year` | Survey year |
| `section` | Section of the ACS table, e.g. `EDUCATIONAL ATTAINMENT` |
| `label` | Measure name, e.g. `Bachelor's degree`. Labels that repeat within a section are prefixed with the row they belong to, e.g. `Native: Male`. |
| `estimate` | Estimate. Percentages are stored as numbers from 0 to 100. |
| `margin_of_error` | 90% margin of error, in the same units as the estimate |
| `unit` | `percent` or `number` |

## Rebuilding the combined file

From the project's main folder:

```
python scripts/make_dataset.py
```
