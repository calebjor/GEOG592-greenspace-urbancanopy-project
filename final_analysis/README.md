# Final Analysis | NC Green Space Equity Project
GEOG 592 | Fall 2026

**Team Members:** Charlotte Strom, Caleb Jordan, Caroline DeGroot

## Overview

This directory contains the final combined analysis for the NC Green Space Equity Project. Our goal is to create a reusable tool that allows viewers to investigate relationships between urban greenspace infrastructure, socioeconomic conditions, and demographic characteristics across Charlotte, Raleigh, and Durham, North Carolina.

The final analysis will combine three independently developed datasets:

- Greenspace: Recreational parks, trail networks, and municipal tree inventories.

- Economics: Household income, poverty, and unemployment.

- Demographics: Population characteristics, race, ethnicity, and age.

These datasets will be integrated using shared Census tract GEOIDs to investigate potential differences in greenspace distribution across communities.

## Research Questions

Our central research question is:

- How does the distribution of urban greenspace infrastructure relate to socioeconomic and demographic characteristics across North Carolina's selected metropolitan areas?

Specific questions include:

1. Do lower-income census tracts have less mapped recreational parkland or trail infrastructure?

2. How do greenspace measurements vary with neighborhood poverty rates and demographic composition?

3. Which census tracts may warrant further investigation for potential greenspace disadvantages?

4. How do these relationships differ across our three study areas?

An important distinction is that greenspace presence within a census tract is not necessarily equivalent to accessibility. Direct accessibility analysis requires additional proximity or transportation-network measurements.

## Project Organization

The final analysis is divided into three sequential notebooks.

01) Combine Project Datasets

File: notebooks/01_combine_datasets.ipynb
- This notebook prepares the complete analysis dataset by combining greenspace, economics, and demographics using shared census tract GEOIDs.

Primary tasks:
- Import the three processed datasets.
- Verify Census tract identifiers and geographic compatibility.
- Check coordinate reference systems and geometry validity.
- Identify missing or unmatched data.
- Merge the datasets using GEOIDs.
- Export a unified spatial dataset.

Expected Output: data/processed/nc_equity_tracts.gpkg and a matching CSV containing integrated attributes.

02) Spatial Equity Analysis

File: notebooks/02_spatial_equity_analysis.ipynb
- This notebook investigates relationships between mapped greenspace infrastructure and community socioeconomic characteristics.

Primary tasks:
- Calculate area-standardized greenspace indicators.
- Evaluate the geographic coverage of municipal inventories.
- Examine relationships between greenspace and household income.
- Investigate greenspace patterns across poverty and demographic variables.
- Conduct appropriate descriptive and exploratory statistical analyses.
- Identify limitations and summarize the resulting patterns.

Expected Output: Statistical summaries, comparison tables, and documented findings.

03) Final Maps and Visualizations

File: notebooks/03_final_maps.ipynb
- This notebook creates the final figures for the project report and presentation.

Primary tasks:
- Create a reusable bivariate mapping function that utilizes the terminal.
- Produce greenspace distribution choropleth maps.
- Map socioeconomic conditions and demographic patterns.
- Create statistical comparison charts.
- Apply consistent titles, legends, units, and geographic references.
- Export final maps and graphics.

Expected Output: Publication-ready maps and charts in outputs/maps/.