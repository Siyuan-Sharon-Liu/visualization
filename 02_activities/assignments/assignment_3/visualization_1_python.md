# Visualization 1: Income and Rental Burden in Toronto

**Dataset:** City of Toronto Open Data, Neighbourhood Profiles 2021  
**Link:** https://open.toronto.ca/dataset/neighbourhood-profiles/

![Python scatterplot of income and rental burden](python_income_housing.png)

**Software used:** Python, with pandas, matplotlib, and seaborn.

**Intended audience:** Toronto policy analysts, housing researchers, urban economics students, and community organizations interested in neighbourhood inequality.

**Message:** This visualization asks whether lower income neighbourhoods face higher rental stress. Each point is a Toronto neighbourhood. The x axis shows median total income in 2020, and the y axis shows the share of tenant households spending at least 30% of income on shelter. Several high burden neighbourhoods sit above 50%, including Bay-Cloverhill at 61.7%.

**Design choices:** I used a scatterplot because slide deck 4 emphasizes that chart choice should match the relationship being shown. Position on a shared scale makes the income and burden relationship easy to compare. Point size shows population, and color separates Neighbourhood Improvement Areas from other neighbourhoods. I labeled the highest burden neighbourhoods directly so the reader does not need to search through a legend.

**Reproducibility:** Very high. The Python script downloads the official workbook from the City of Toronto CKAN API, reshapes the selected rows, saves a cleaned CSV, and exports the figure. Someone else can rerun `assignment_3_python.py` to recreate the same plot.

**Accessibility:** I used a high contrast, color blind friendly palette, clear axis labels, direct labels for key points, and a plain title. The plot does not rely only on color because the labels, axes, and point positions carry the main message. Alt text is included through the image caption above.

**Impacted people and communities:** Renters, lower income households, neighbourhood organizations, and local governments could be affected by how this graph frames housing stress. The visualization can support advocacy.

**Feature selection:** I included median income, rental burden, population, and neighbourhood improvement designation because they connect directly to urban economics and housing affordability. I excluded many other census variables to keep the story focused.

**Underwater labour:** The hidden work included finding the official data endpoint, checking row labels in a wide Excel file, cleaning numeric fields, choosing accessible colors, testing image output, and deciding which neighbourhoods to label.
