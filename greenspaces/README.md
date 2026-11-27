# Greenspace Data — Green Space Equity Project

## Overview

This portion of the project examines the spatial distribution of urban green infrastructure across Charlotte, Raleigh, and Durham, North Carolina. Using municipal GIS datasets, we analyze recreational park boundaries, trail networks, and municipal tree inventories to understand how greenspace infrastructure is distributed geographically.

The greenspace analysis establishes a spatial foundation for the broader Green Space Equity Project. Its outputs will be integrated with economic and demographic data to investigate potential disparities in greenspace access across North Carolina's urban communities.


## Research Objectives

- Collect and clean comparable greenspace datasets for Charlotte, Raleigh, and Durham.

- Map the distribution of recreational parks, trails, and municipal tree inventories.

- Calculate park acreage, recreational trail mileage, and inventoried tree records.

- Compare greenspace infrastructure across the three study areas.

- Calculate greenspace measurements at the census tract level for integration with socioeconomic and demographic data.


## Data Sources

Nine municipal greenspace datasets were collected, representing three infrastructure categories for each city.


**Charlotte**

1. Existing Greenways — City of Charlotte
- Recreational greenways and trail segments.
- Geometry: Line

2. Park Boundaries — City of Charlotte
- Park and recreation property boundaries.
- Geometry: Polygon

3. Charlotte Tree Inventory — TreePlotter
- Inventoried trees associated with Charlotte's tree management program.
- Geometry: Point


**Raleigh**

1. Raleigh Greenway Trails — City of Raleigh
- Recreational trail network, including trail classifications and operating status.
- Geometry: Line.

2. Raleigh Parks — City of Raleigh
- Parks and recreation properties managed by Raleigh PRCR.
- Geometry: Polygon.

3. Raleigh Street and Park Trees — City of Raleigh
- Inventoried trees in public rights-of-way and parks.
- Geometry: Point

**Durham**

1. Existing and Proposed Trails — City and County of Durham
- Trail inventory filtered to existing recreational trail features.
- Geometry: Line

2. Parks — City and County of Durham
- Public parks and recreational facilities.
- Geometry: Polygon

3. Trees and Planting Sites — City and County of Durham
- Municipal tree and planting-site inventory, filtered to existing trees.
- Geometry: Point

**Additional geographic reference:** 2024 U.S. Census TIGER/Line census tract boundaries for North Carolina, used to establish geographic boundaries and shared GEOIDs.

## Project Files and Outputs


**Notebooks**

notebooks/download_greenspace_data.ipynb — Data collection, cleaning, projection, validation, and processed dataset exports.

notebooks/greenspace_analysis.ipynb — Greenspace mapping, infrastructure measurements, comparisons, and census tract spatial analysis.


**Processed Data**

The data/processed/ directory contains the nine cleaned city-specific GeoPackages and:

greenspace_tract_metrics.gpkg — Census tract geometries with greenspace measurements.


**Tables**

The outputs/tables/ directory contains:

park_area_summary.csv

trail_length_summary.csv

tree_inventory_summary.csv

greenspace_city_comparison.csv

greenspace_tract_metrics.csv


**Maps and Figures**

The outputs/maps/ directory contains city greenspace infrastructure maps and comparison charts for park acreage, trail mileage, and tree records.


## Limitations

Several limitations must be considered when interpreting these results.

1. **Municipal versus county coverage:** Census tract measurements were calculated across Mecklenburg, Wake, and Durham counties, while greenspace datasets primarily represent municipal inventories. Zero values may reflect areas outside municipal dataset coverage rather than a true absence of greenspace.

2. **Tree inventory versus canopy:** Inventoried municipal tree points do not measure total tree abundance, canopy coverage, or vegetation density.

3. **Differences in data collection:** Municipalities may differ in how they classify, maintain, and record recreational infrastructure.

4. **Greenspace availability versus accessibility:** Park acreage and trail mileage within a census tract do not directly indicate how easily residents can access these resources.

5. **Geographic discrepancies:** Approximately 20.31 miles of Durham trail linework fell outside the selected Durham County tract coverage. Small numbers of tree records also remained unassigned to study-area tracts.

6. **Unstandardized measurements:** Citywide totals are not adjusted for population, city area, or neighborhood size and should not be interpreted as direct measures of environmental equity.


## Conclusions and Next Steps

The greenspace analysis demonstrates substantial variation in the mapped recreational infrastructure of Charlotte, Raleigh, and Durham. Different cities lead in different measurements, emphasizing the importance of evaluating multiple dimensions of urban greenspace.

The completed analysis provides an integrated spatial dataset containing recreational park acreage, trail mileage, and municipal tree records for 603 census tracts.

The next stage of the project will take place on the main branch, where these measurements will be integrated with economic and demographic variables using shared GEOIDs.

Future analysis should account for municipal dataset coverage, standardize appropriate measurements by geographic area or population, and evaluate relationships between greenspace distribution and neighborhood socioeconomic characteristics.


## Source Links

(1) https://data.charlottenc.gov/datasets/charlotte::greenways-1/explore?location=35.255100%2C-80.846150%2C9

(2) https://data.charlottenc.gov/datasets/ba79f09452554f4ab81d93671bdc3a03/explore?location=35.235378%2C-80.762145%2C10

(3) https://pg-cloud.com/CharlotteNC/

(4) https://data-ral.opendata.arcgis.com/datasets/raleigh-greenway-trails/explore?location=35.832891%2C-78.624823%2C10

(5) https://data.raleighnc.gov/datasets/43b5d6bf9d6e400599498d052545d331/explore?location=35.843812%2C-78.558385%2C10

(6) https://data.raleighnc.gov/datasets/38816a0883944cdab97c79662f946462/explore?location=35.789193%2C-78.658811%2C15

(7) https://live-durhamnc.opendata.arcgis.com/datasets/existing-and-proposed-trails/explore?filters=eyJTVEFUVVMiOlsiRXhpc3RpbmciXX0%3D&location=36.022282%2C-78.846738%2C10&showTable=true

(8) https://live-durhamnc.opendata.arcgis.com/datasets/c754d7bd748f49ceaaf60bd84bc6f2a7/about

(9) https://live-durhamnc.opendata.arcgis.com/datasets/58d3bc8776804c2baa87a0688975e72f/explore?filters=eyJwcmVzZW50IjpbIlRyZWUiXX0%3D&location=35.978500%2C-78.894250%2C11&showTable=true
