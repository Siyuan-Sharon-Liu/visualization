# Visualization 2: Highest Rental Burden Neighbourhoods

**Dataset:** City of Toronto Open Data, Neighbourhood Profiles 2021  
**Link:** https://open.toronto.ca/dataset/neighbourhood-profiles/

![R bar chart of highest rental burden neighbourhoods](r_housing_burden.png)

**Software used:** R, with dplyr, readxl, ggplot2, and scales.

**Intended audience:** City staff, housing advocates, and residents who want a quick view of where rental affordability pressure is most severe.

**Message:** This chart ranks the 12 Toronto neighbourhoods with the highest share of tenant households spending 30% or more of income on shelter. Bay-Cloverhill is highest at 61.7%, followed by Yonge-Bay Corridor at 55.9% and Yonge-Doris at 55.1%. The chart is meant to identify priority places rather than explain every possible cause.

**Design choices:** I used a horizontal bar chart because it works well for ranking categories with long neighbourhood names. Slide deck 4 argues that visualizations are rhetorical objects, so I chose a direct ranking format that makes the policy message clear. The bars use one color to avoid unnecessary decoration, and the percentages are printed next to the bars to reduce reading effort.

**Reproducibility:** The R script can read the cleaned CSV created by the Python script. If that file is missing, it downloads the official City of Toronto workbook and rebuilds the same analysis table. This follows slide deck 3 because the data source, transformations, and plotting code are all available.

**Accessibility:** Slide deck 7 stresses clear, predictable, barrier free design. I used a simple layout, high contrast text, readable labels, and direct numeric annotations. The plot does not require color comparison, which helps viewers with color vision differences.

**Impacted people and communities:** The communities shown in the ranking may be affected by public interpretation of housing need. The chart could help renters and advocacy groups argue for more attention, but it could also stigmatize neighbourhoods if read without context.

**Feature selection:** I included only tenant burden and neighbourhood name because this figure is a focused ranking. I excluded income and population here because those variables appear in the Python scatterplot. Together, the two charts give both a relationship view and a priority list.

**Underwater labour:** The hidden work included checking whether the data portal resource was current, writing fallback download logic, selecting a top 12 threshold, formatting long labels, and testing the R output.
