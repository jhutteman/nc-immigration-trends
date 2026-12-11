"""
Combine the yearly ACS S0201 downloads in data/raw/ into one tidy table: data/acs_nc_2012_2023.csv

Each raw file is the U.S. Census Bureau's American Community Survey (ACS) 1-year
Selected Population Profile (table S0201) for North Carolina, total population.
There is one file per year from 2012 to 2023, except 2020: the Census Bureau didn't
release standard 1-year estimates for 2020 because of pandemic data-collection problems.

The output has one row per year and measure, with these columns:
    year, section, label, estimate, margin_of_error, unit

"section" is the table section the row sits in (for example EDUCATIONAL ATTAINMENT).
It's needed because some labels, like "Male" and "Female", appear in more than one
section.

Usage (from the repository root):
    python scripts/make_dataset.py
"""

import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
OUTPUT_PATH = ROOT / "data" / "acs_nc_2012_2023.csv"


def clean_label(text) -> str:
    """Strip padding and make labels consistent across years."""
    text = str(text).replace("\xa0", " ").strip()
    # The Census Bureau switched from "Foreign born" to "Foreign-born" in 2023
    text = text.replace("Foreign-born", "Foreign born").replace("FOREIGN-BORN", "FOREIGN BORN")
    # "...of the householder under 18 years" was "...under 18 years" in earlier years
    text = text.replace("With own children of the householder under 18 years",
                        "With own children under 18 years")
    return re.sub(r"\s+", " ", text)


def parse_value(text):
    """Convert '2,550,114', '40.1%' or '±15,371' to a number and a unit."""
    if pd.isna(text):
        return None, None
    text = str(text).replace("±", "").replace(",", "").strip()
    unit = "percent" if text.endswith("%") else "number"
    try:
        return float(text.rstrip("%")), unit
    except ValueError:
        return None, None


def read_year(path: Path, year: int) -> pd.DataFrame:
    raw = pd.read_excel(path, header=None)

    # The first rows hold the geography and population group, then the column headers
    geography, group = raw.iloc[0, 1], raw.iloc[1, 1]
    if geography != "North Carolina" or group != "Total population":
        raise ValueError(f"{path.name}: expected North Carolina / Total population, "
                         f"got {geography} / {group}")

    rows, section = [], None
    for label, estimate, moe in raw.iloc[3:, :3].itertuples(index=False):
        if pd.isna(label):
            continue
        label = clean_label(label)
        value, unit = parse_value(estimate)
        if value is None:  # rows without a value are section headings
            section = label
            continue
        rows.append({
            "year": year,
            "section": section,
            "label": label,
            "estimate": value,
            "margin_of_error": parse_value(moe)[0],
            "unit": unit,
        })
    df = pd.DataFrame(rows)

    # Some labels repeat within a section, like "Male" and "Female" under both "Native"
    # and "Foreign born". Name those after the row they belong to, e.g. "Native: Male".
    repeated = df.duplicated(subset=["section", "label"], keep=False)
    repeated_labels = set(df.loc[repeated, "label"])
    parent = None
    for i, label in df["label"].items():
        if label not in repeated_labels:
            parent = label
        elif repeated[i]:
            df.at[i, "label"] = f"{parent}: {label}"
    return df


def main() -> None:
    files = sorted(RAW_DIR.glob("acs_s0201_nc_*.xlsx"))
    if not files:
        raise SystemExit(f"No raw files found in {RAW_DIR}")

    frames = [read_year(path, int(path.stem[-4:])) for path in files]
    data = pd.concat(frames, ignore_index=True)

    # Within a section, labels must be unique for each year
    dupes = data.duplicated(subset=["year", "section", "label"], keep=False)
    if dupes.any():
        print("Duplicate labels within a section (keeping the first):")
        print(data.loc[dupes, ["year", "section", "label"]].drop_duplicates().to_string())
        data = data.drop_duplicates(subset=["year", "section", "label"], keep="first")

    data.to_csv(OUTPUT_PATH, index=False)
    years = sorted(data["year"].unique())
    print(f"Saved {len(data)} rows for {len(years)} years ({years[0]}-{years[-1]}) to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
