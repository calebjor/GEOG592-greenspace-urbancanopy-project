## Economic Data Analysis | NC Green Space Equity

**Contributor:** Caroline DeGroodt
**Branch:** economic-data
**Course:** GEOG 592 — Fall 2026

## Overview

This portion of the project focuses on collecting and analyzing economic and socioeconomic data across North Carolina to investigate potential relationships between economic conditions and access to urban green space.

Using Python, pandas, and GeoPandas, we collected, cleaned, and analyzed economic data for 2,672 North Carolina census tracts. The resulting datasets and maps provide a foundation for comparing economic characteristics with green space availability and demographic patterns.

## Data Sources

All economic estimates come from the 2024 American Community Survey (ACS) 5-Year Estimates, covering 2020–2024.

1. Median Household Income (B19013)
   - Median annual household income
2. Poverty Status (B17001)
   - Population below the poverty threshold and population for whom poverty status is determined
3. Employment Status (B23025)
   - Civilian labor force and unemployed population
4. 2024 TIGER/Line Census Tracts
   - North Carolina geographic boundaries

## Results

The analysis produced three statewide choropleth maps showing median household income, poverty rates, and unemployment rates. Six additional maps examine household income and poverty rates in Mecklenburg, Wake, and Orange counties.

**Data validation:** All 2,672 census tracts were preserved, with no unmatched geographic records or invalid geometries. Missing indicators include 38 income estimates, 32 poverty rates, and 28 unemployment rates.