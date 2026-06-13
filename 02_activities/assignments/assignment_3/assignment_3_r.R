# Assignment 3 visualization 2
# Uses R and ggplot2 to show neighbourhoods with the highest rental burden.

library(dplyr)
library(ggplot2)
library(readxl)
library(scales)

`%||%` <- function(x, y) {
  if (is.null(x)) y else x
}

data_url <- paste0(
  "https://ckan0.cf.opendata.inter.prod-toronto.ca/dataset/",
  "6e19a90f-971c-46b3-852c-0c48c436d1fc/resource/",
  "19d4a806-7385-4889-acf2-256f1e079060/download/",
  "nbhd_2021_census_profile_full_158model.xlsx"
)

script_arg <- grep("^--file=", commandArgs(FALSE), value = TRUE)
script_path <- if (length(script_arg) > 0) {
  normalizePath(sub("^--file=", "", script_arg[1]))
} else {
  normalizePath("assignment_3_r.R")
}
out_dir <- dirname(script_path)
csv_path <- file.path(out_dir, "neighbourhood_housing_income_2021.csv")
fig_path <- file.path(out_dir, "r_housing_burden.png")

to_number <- function(x) {
  as.numeric(gsub(",", "", trimws(as.character(x))))
}

build_analysis_table <- function(workbook_path) {
  raw <- read_excel(workbook_path, sheet = "hd2021_census_profile", col_names = FALSE)
  labels <- trimws(as.character(raw[[1]]))

  extract_row <- function(label) {
    row_index <- which(labels == label)
    if (length(row_index) == 0) {
      stop(paste("Indicator not found:", label))
    }
    to_number(unlist(raw[row_index[1], -1]))
  }

  data.frame(
    neighbourhood_number = to_number(unlist(raw[2, -1])),
    neighbourhood = as.character(unlist(raw[1, -1])),
    tsns_designation = as.character(unlist(raw[3, -1])),
    population = extract_row("Total - Age groups of the population - 25% sample data"),
    median_income = extract_row("Median total income in 2020  among recipients ($)"),
    renter_households = extract_row("Renter"),
    owner_households = extract_row("Owner"),
    tenant_burden_pct = extract_row("% of tenant households spending 30% or more of its income on shelter costs"),
    median_rent = extract_row("Median monthly shelter costs for rented dwellings ($)"),
    median_home_value = extract_row("Median value of dwellings ($)")
  ) |>
    mutate(
      total_households = owner_households + renter_households,
      renter_share_pct = renter_households / total_households * 100,
      is_nia = grepl("Neighbourhood Improvement Area", tsns_designation)
    ) |>
    filter(!is.na(tenant_burden_pct), !is.na(median_income))
}

if (file.exists(csv_path)) {
  neighbourhoods <- read.csv(csv_path)
} else {
  temp_file <- tempfile(fileext = ".xlsx")
  download.file(data_url, temp_file, mode = "wb")
  neighbourhoods <- build_analysis_table(temp_file)
  write.csv(neighbourhoods, csv_path, row.names = FALSE)
}

top_burden <- neighbourhoods |>
  arrange(desc(tenant_burden_pct)) |>
  slice_head(n = 12) |>
  mutate(neighbourhood = reorder(neighbourhood, tenant_burden_pct))

plot <- ggplot(top_burden, aes(x = tenant_burden_pct, y = neighbourhood)) +
  geom_col(fill = "#0072B2", width = 0.72) +
  geom_text(
    aes(label = paste0(round(tenant_burden_pct, 1), "%")),
    hjust = -0.12,
    size = 3.4,
    colour = "#222222"
  ) +
  scale_x_continuous(
    labels = label_percent(scale = 1),
    limits = c(0, max(top_burden$tenant_burden_pct) + 8),
    expand = expansion(mult = c(0, 0.02))
  ) +
  labs(
    title = "Where rental burden is highest in Toronto",
    subtitle = "Share of tenant households spending 30% or more of income on shelter, 2021",
    x = "Tenant households above the 30% shelter-cost threshold",
    y = NULL,
    caption = "Source: City of Toronto Open Data, Neighbourhood Profiles 2021."
  ) +
  theme_minimal(base_size = 12) +
  theme(
    plot.title = element_text(face = "bold", size = 15),
    plot.subtitle = element_text(size = 10.5),
    panel.grid.major.y = element_blank(),
    panel.grid.minor = element_blank(),
    panel.background = element_rect(fill = "white", colour = NA),
    plot.background = element_rect(fill = "white", colour = NA),
    axis.text.y = element_text(size = 9),
    plot.caption = element_text(hjust = 0, colour = "#444444")
  )

ggsave(fig_path, plot, width = 10, height = 6.5, dpi = 300, bg = "white")
message("Wrote ", fig_path)
