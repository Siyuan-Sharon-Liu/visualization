"""Assignment 3 visualization 1.

Downloads Toronto Neighbourhood Profiles 2021 data, reshapes selected
housing and income indicators, and exports a Python scatterplot.
"""

from pathlib import Path
from tempfile import NamedTemporaryFile

import matplotlib.pyplot as plt
import pandas as pd
import requests
import seaborn as sns


DATA_URL = (
    "https://ckan0.cf.opendata.inter.prod-toronto.ca/dataset/"
    "6e19a90f-971c-46b3-852c-0c48c436d1fc/resource/"
    "19d4a806-7385-4889-acf2-256f1e079060/download/"
    "nbhd_2021_census_profile_full_158model.xlsx"
)

OUT_DIR = Path(__file__).resolve().parent
CSV_OUT = OUT_DIR / "neighbourhood_housing_income_2021.csv"
FIG_OUT = OUT_DIR / "python_income_housing.png"

INDICATORS = {
    "population": "Total - Age groups of the population - 25% sample data",
    "median_income": "Median total income in 2020  among recipients ($)",
    "renter_households": "Renter",
    "owner_households": "Owner",
    "tenant_burden_pct": "% of tenant households spending 30% or more of its income on shelter costs",
    "median_rent": "Median monthly shelter costs for rented dwellings ($)",
    "median_home_value": "Median value of dwellings ($)",
}


def download_workbook() -> Path:
    """Download the official City of Toronto workbook to a temporary file."""
    response = requests.get(DATA_URL, timeout=60)
    response.raise_for_status()
    temp_file = NamedTemporaryFile(delete=False, suffix=".xlsx")
    temp_file.write(response.content)
    temp_file.close()
    return Path(temp_file.name)


def to_number(value):
    if pd.isna(value):
        return pd.NA
    return pd.to_numeric(str(value).replace(",", "").strip(), errors="coerce")


def build_analysis_table(workbook_path: Path) -> pd.DataFrame:
    raw = pd.read_excel(workbook_path, sheet_name="hd2021_census_profile", header=None)

    neighbourhood_names = raw.iloc[0, 1:]
    neighbourhood_numbers = raw.iloc[1, 1:]
    tsns = raw.iloc[2, 1:]

    table = pd.DataFrame(
        {
            "neighbourhood_number": neighbourhood_numbers.values,
            "neighbourhood": neighbourhood_names.values,
            "tsns_designation": tsns.values,
        }
    )

    labels = raw.iloc[:, 0].astype(str).str.strip()
    for column, label in INDICATORS.items():
        row_match = raw.loc[labels == label.strip()]
        if row_match.empty:
            raise ValueError(f"Indicator not found: {label}")
        table[column] = row_match.iloc[0, 1:].map(to_number).values

    table["total_households"] = table["owner_households"] + table["renter_households"]
    table["renter_share_pct"] = table["renter_households"] / table["total_households"] * 100
    table["is_nia"] = table["tsns_designation"].str.contains(
        "Neighbourhood Improvement Area", na=False
    )

    numeric_cols = [
        "population",
        "median_income",
        "renter_households",
        "owner_households",
        "tenant_burden_pct",
        "median_rent",
        "median_home_value",
        "total_households",
        "renter_share_pct",
    ]
    for col in numeric_cols:
        table[col] = pd.to_numeric(table[col], errors="coerce")

    return table.dropna(subset=["median_income", "tenant_burden_pct", "population"])


def make_plot(data: pd.DataFrame) -> None:
    sns.set_theme(style="whitegrid", font_scale=1.0)
    fig, ax = plt.subplots(figsize=(10, 6.5))

    palette = {
        False: "#0072B2",
        True: "#D55E00",
    }

    sns.scatterplot(
        data=data,
        x="median_income",
        y="tenant_burden_pct",
        size="population",
        sizes=(40, 550),
        hue="is_nia",
        palette=palette,
        alpha=0.78,
        edgecolor="white",
        linewidth=0.6,
        ax=ax,
    )

    high_burden = data.nlargest(5, "tenant_burden_pct")
    for _, row in high_burden.iterrows():
        ax.annotate(
            row["neighbourhood"],
            (row["median_income"], row["tenant_burden_pct"]),
            xytext=(7, 5),
            textcoords="offset points",
            fontsize=8,
            color="#222222",
        )

    ax.set_title(
        "Toronto neighbourhoods with lower incomes tend to face higher rental burden",
        loc="left",
        fontsize=14,
        weight="bold",
    )
    ax.set_xlabel("Median total income among recipients, 2020 (CAD)")
    ax.set_ylabel("Tenant households spending 30% or more of income on shelter (%)")
    ax.xaxis.set_major_formatter(lambda x, _: f"${x/1000:.0f}k")
    ax.set_ylim(0, max(60, data["tenant_burden_pct"].max() + 5))

    handles, labels = ax.get_legend_handles_labels()
    if handles:
        label_map = {"False": "Other neighbourhood", "True": "Neighbourhood Improvement Area"}
        new_labels = [label_map.get(label, label) for label in labels]
        ax.legend(handles, new_labels, title="Designation / population", frameon=True)

    ax.text(
        0,
        -0.2,
        "Source: City of Toronto Open Data, Neighbourhood Profiles 2021. "
        "Point size shows population.",
        transform=ax.transAxes,
        fontsize=9,
        color="#444444",
    )

    fig.tight_layout()
    fig.savefig(FIG_OUT, dpi=300, bbox_inches="tight")


def main() -> None:
    workbook_path = download_workbook()
    data = build_analysis_table(workbook_path)
    data.to_csv(CSV_OUT, index=False)
    make_plot(data)
    print(f"Wrote {CSV_OUT}")
    print(f"Wrote {FIG_OUT}")


if __name__ == "__main__":
    main()
