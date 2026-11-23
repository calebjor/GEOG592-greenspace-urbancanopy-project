# Demographic Data — Green Space Equity Project

## Overview

This portion of the project focuses on collecting, cleaning, and mapping demographic data across North Carolina to investigate potential inequalities in access to urban green spaces and tree canopy. 

Using Python, pandas, and GeoPandas, I collected, cleaned, and analyzed demographic information for 2,672 North Carolina census tracts. The resulting geographic dataset provides a foundation for comparing population characteristics with public green spaces, tree canopy coverage, and economic conditions.

## Data Sources

All demographic estimates come from the 2024 American Community Survey (ACS) 5-Year Estimates, covering 2020–2024.

1. Race & Ethnicity (B03002)
  - Race and Hispanic/Latino origin
2. Age Distribution (B01001)
  - Population under 18
3. Total Population (B01003)
  - Population estimates
4. Geographic Boundaries (2024 TIGER/Line)
  - North Carolina census tract polygons

Demographic data were retrieved using the U.S. Census Bureau API, while geographic boundaries were obtained from Census TIGER/Line shapefiles.

## Results & Validation

- 2,672 census tracts successfully joined and exported.
- 0 unmatched geographic records.
- 0 invalid or empty geometries.
- 22 zero-population tracts, with demographic percentages left undefined.
- 7 maps created: Four statewide demographic maps and three county-level maps covering Mecklenburg, Wake, and Orange counties.

Population density is concentrated around major metropolitan areas, while racial, ethnic, and age characteristics vary geographically.

These findings provide demographic context but do not independently demonstrate disparities in green space accessibility.