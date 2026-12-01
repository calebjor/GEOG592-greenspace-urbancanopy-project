# Green Space Accessibility & Urban Canopy Equity in North Carolina

GEOG 592 | Fall 2026 | Final Project

**Team Members:** Charlotte Strom, Caleb Jordan, Caroline DeGroodt

## Project Overview

Access to public green spaces is an important component of environmental equity. Urban parks, recreational trails, and trees provide environmental and social benefits, including opportunities for recreation, improved environmental conditions, and potential reductions in exposure to urban heat. However, these resources are not necessarily distributed equally across communities.

This project uses Python-based geospatial analysis to investigate relationships between mapped green infrastructure and socioeconomic and demographic characteristics across three North Carolina metropolitan study areas: Charlotte, Raleigh, and Durham.

We integrated municipal greenspace inventories with economic and demographic information from the U.S. Census Bureau to examine differences in recorded green infrastructure across census tracts.

Our analysis includes three primary greenspace indicators:
- Recreational park acreage: Total mapped recreational parkland within each census tract.
- Recreational trail mileage: Total mapped recreational trail length within each census tract.
- Municipal tree inventory records: Number of recorded municipal trees within each census tract.

These measurements were combined with variables including median household income, poverty rates, population density, racial and ethnic composition, and age characteristics.

The project ultimately produced a unified spatial dataset containing 603 census tracts across Mecklenburg, Wake, and Durham counties, alongside statistical summaries, geographic visualizations, and an exploratory identification of locations where recorded greenspace disadvantages may overlap with socioeconomic disadvantage.

Although the broader project addresses greenspace accessibility and urban canopy equity, the current analysis primarily measures the distribution of recorded green infrastructure, rather than direct walking accessibility or comprehensive tree canopy coverage.

## Research Questions and Objectives

### Primary Research Question

How does the distribution of urban green infrastructure relate to socioeconomic and demographic characteristics across selected North Carolina metropolitan areas?

**Supporting Questions**
- How do recorded recreational parks, trail networks, and municipal tree inventories vary across the three study areas?
- Are neighborhood income, poverty rates, or demographic characteristics associated with differences in recorded greenspace infrastructure?
- How do greenspace measurements vary between census tracts with different population densities?
- Where do relatively low recorded greenspace measurements overlap with socioeconomic disadvantage?
- How can a reproducible Python workflow support further investigation of environmental equity?

### Project Objectives
- Collect and standardize municipal greenspace datasets for Charlotte, Raleigh, and Durham.
- Calculate park acreage, recreational trail mileage, and municipal tree inventory counts at the census tract level.
- Collect and prepare economic and demographic indicators from the U.S. Census Bureau.
- Integrate environmental, economic, and demographic datasets through shared census tract geographic identifiers.
- Develop comparable greenspace indicators that account for differences in census tract area.
- Evaluate statistical relationships between greenspace distribution and neighborhood characteristics.
- Identify census tracts where potential recorded greenspace and socioeconomic disadvantages overlap.
- Produce maps, statistical figures, and reusable analytical outputs to communicate the results.

## Why Python?

Python provides several advantages for integrating geographic information from different sources and conducting reproducible spatial analysis.

1. Automation and Efficiency

Our project incorporates nine municipal greenspace datasets, each with different data structures, geometry types, and attribute classifications.

Python enabled us to automate data filtering, geometry validation, coordinate transformation, and data export rather than manually repeating these operations in desktop GIS software.


2. Spatial Analysis

Using GeoPandas and Shapely, we performed geospatial operations including:
- Calculating polygon areas and line lengths.
- Reprojecting datasets into a shared coordinate reference system.
- Intersecting park polygons with census tract boundaries.
- Measuring trail lengths within census tracts.
- Assigning municipal tree inventory points to geographic areas.
- Generating tract-level spatial indicators.


3. Data Integration

Python's pandas and GeoPandas libraries allowed us to combine spatial and tabular datasets using standardized 11-digit Census tract GEOID identifiers. This made it possible to connect greenspace infrastructure with neighborhood economic and demographic characteristics.


4. Reproducibility and Validation

Jupyter notebooks provide an organized record of our analytical process, including the code, explanations, validation checks, tables, and visualizations. This structure allows the analysis to be reviewed, modified, and rerun when updated data become available.


5. Statistical Analysis and Visualization

Python allowed us to calculate descriptive statistics, standardized infrastructure indicators, and Spearman rank correlations. Matplotlib was used to create statistical charts and geographic visualizations that communicate the relationships observed in our data.

## Required Packages

The project was developed using Python and Jupyter notebooks. The primary Python packages used throughout the workflow include:

pandas
- Tabular data cleaning, merging, and summarization


geopandas
- Spatial data management, GIS operations, and geographic joins


numpy
- Numerical operations and calculations


matplotlib
- Statistical charts and geographic visualizations


scipy
- Statistical analysis, including Spearman correlations


shapely
- Geometry validation, intersection, and spatial calculations


pyogrio
- Reading and writing geospatial datasets


jupyterlab
- Running and documenting Python notebooks

## Installation

Install the primary dependencies using:

python -m pip install pandas geopandas numpy matplotlib scipy shapely pyogrio jupyterlab

- A Python environment with compatible geospatial library versions is required.

- Some source-processing notebooks may require additional dependencies depending on their specific input formats. Users should check the import cells of individual notebooks before running the entire workflow.

## Repository Structure

The GitHub repository is organized into three independent data workstreams and one final combined analysis.

Each individual workstream contains additional documentation describing its original datasets, preprocessing procedures, and analytical outputs.

The final_analysis/ directory contains the integrated analysis used to investigate relationships across all three workstreams.

## Data Sources

### Greenspace Data

Greenspace information was obtained from municipal and county open-data inventories for Charlotte, Raleigh, and Durham.

The project uses nine primary greenspace datasets representing three infrastructure categories across the three study areas.

1. Charlotte / Mecklenburg County

- Existing Greenways — City of Charlotte
    - Geographic line features representing greenways and related recreational trail infrastructure.
    - Source: Charlotte Greenways
- Park Boundaries — City of Charlotte / Mecklenburg County
    - Geographic polygons representing park and recreation properties and associated classifications.
    - Source: Charlotte Park Boundaries
- Charlotte Tree Inventory — TreePlotter
    - Municipal tree inventory containing point locations and tree-related attribute information.
    - Source: Charlotte Tree Inventory

2. Raleigh / Wake County
- Raleigh Greenway Trails — City of Raleigh
    - Recreational trail information including trail classifications, conditions, and operational status.
    - Source: Raleigh Greenway Trails
- Raleigh Parks — City of Raleigh
    - Geographic inventory of park properties managed by Raleigh Parks, Recreation and Cultural Resources.
    - Source: Raleigh Park Boundaries
- Raleigh Street and Park Trees — City of Raleigh
    - Municipal tree inventory covering recorded trees in public rights-of-way and park properties.
    - Source: Raleigh Tree Inventory

3. Durham / Durham County
- Existing and Proposed Trails — City and County of Durham
    - Trail inventory containing recreational trail classifications and development status. Our processed dataset retains relevant existing recreational trail features.
    - Source: Durham Trails
- Durham Parks — City and County of Durham
    - Geographic polygons representing parks and recreational facilities.
    - Source: Durham Parks
- Durham Trees and Planting Sites — City and County of Durham
    - Tree inventory containing recorded tree locations and associated attributes. Our analysis retains existing tree records and excludes clearly erroneous locations.
    - Source: Durham Trees and Planting Sites

### Economic Data

Economic indicators were collected from the 2024 American Community Survey (ACS) 5-Year Estimates, covering the 2020–2024 survey period. Variables include:

1. Median household income — ACS Table B19013.
    - Source: U.S. Census Bureau ACS Data

2. Poverty status — ACS Table B17001.
    - Source: U.S. Census Bureau ACS Data

3. Employment status — ACS Table B23025.
    - Source: U.S. Census Bureau ACS Data

### Demographic Data

Demographic characteristics were collected using U.S. Census Bureau population datasets, including 2024 ACS estimates. Variables include:

1. Total population.
    - Source: U.S. Census Bureau Data

2. Racial and ethnic composition.
    - Source: U.S. Census Bureau Data

3. Hispanic or Latino population.
    - Source: U.S. Census Bureau Data

4. Population under age 18.
    - Source: U.S. Census Bureau Data

5. Population density.
    - Source: U.S. Census Bureau Data

### Geographic Boundaries

Census tract boundaries were obtained from the U.S. Census Bureau's 2024 TIGER/Line geographic boundary files.
- Source: 2024 TIGER/Line Shapefiles

## Data Source Links 

[Charlotte Open Data](https://data.charlottenc.gov/)
- [Charlotte Tree Inventory](https://pg-cloud.com/CharlotteNC/)
- [Raleigh Open Data](https://data.raleighnc.gov/)
- [Durham Open Data](https://live-durhamnc.opendata.arcgis.com/)
- [U.S. Census Bureau ACS](https://www.census.gov/programs-surveys/acs)
- [2024 TIGER/Line Boundaries](https://www.census.gov/geographies/mapping-files/time-series/geo/tiger-line-file.2024.html)

## How to Run

Install the required packages listed above, open the repository in
VS Code, and run these notebooks in order:

1. `final_analysis/notebooks/01_combine_datasets.ipynb`
   Joins processed datasets using Census tract GEOIDs.
2. `final_analysis/notebooks/02_spatial_equity_analysis.ipynb`
   Calculates greenspace indicators and statistical relationships.
3. `final_analysis/notebooks/03_final_maps.ipynb`
   Generates final maps and figures.

**Inputs:** Processed datasets in the `greenspaces/`, `economics/`,
and `demographics/` data/processed folders.

**Outputs:** Integrated GeoPackage in `final_analysis/data/processed/`,
with figures and tables in `final_analysis/outputs/`.

Preserve the repository's folder structure and notebook working directories.

## Usage Example

Our program identified 109 census tracts where relatively low recorded greenspace overlapped with socioeconomic disadvantage.

- [Example Notebook](final_analysis/notebooks/03_final_maps.ipynb)
- [Resulting Map](final_analysis/outputs/maps/13_potential_greenspace_disadvantages.png)

These are exploratory findings, not confirmed accessibility disparities.

## Contributions and Acknowledgments

- **Caleb Jordan:** Demographic data retrieving, cleaning, and spatial analysis... Greenspace data cleaning, repository organization, and documentation.
- **Charlotte Strom:** Greenspace data contributions, spatial equity
  analysis, and statistical evaluation.
- **Caroline DeGroodt:** Economic data analysis, final mapping,
  and visualization.

**Data:** U.S. Census Bureau and Charlotte, Raleigh, and Durham
municipal open-data sources.

**AI Assistance:** ChatGPT assisted with Python code debugging, Selecting important data tests for the clearest relationship results, and proper interpretation of table/map outputs 

AI-assisted outputs were reviewed using notebook results and data
validation checks so each member of the team understood how the code worked and what the results conveyed

## Results and Evaluation

See our [Results and Evaluation Report](final_analysis/results.md) for the project's findings, figures, validation procedures, and limitations.