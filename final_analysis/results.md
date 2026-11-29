# Results & Evaluation

**Project:** Green Space Accessibility & Urban Canopy Equity in North Carolina  
**Course:** GEOG 592 — Fall 2026  
**Team:** Caleb Jordan, Charlotte Strom, Caroline DeGroodt

## 1. Results Overview

This project integrated greenspace, economic, and demographic datasets to investigate the distribution of recorded urban green infrastructure across Mecklenburg, Wake, and Durham counties in North Carolina.

The final dataset contains **603 census tracts**, combining recreational park acreage, trail mileage, municipal tree inventory records, and socioeconomic characteristics.

Our analysis examined geographic differences in recorded greenspace infrastructure, statistical relationships with neighborhood characteristics, and locations where potential greenspace disadvantages overlap with socioeconomic disadvantage.

## 2. Key Results

### Greenspace Distribution

Our analysis revealed differences in recorded green infrastructure across the three study areas.

| Study Area | Park Acres | Trail Miles | Municipal Tree Records |
|---|---:|---:|---:|
| Charlotte / Mecklenburg | 15,554.89 | 122.94 | 199,468 |
| Durham County | 1,759.86 | 127.70 | 23,729 |
| Raleigh / Wake | 5,070.11 | 97.35 | 207,826 |

Charlotte had the greatest recorded recreational park acreage, Durham had the greatest recreational trail mileage, and Raleigh had the largest municipal tree inventory.

These measurements reflect the available municipal datasets and do not directly establish differences in actual greenspace accessibility.

### Socioeconomic and Demographic Relationships

Spearman correlation analysis identified two notable statistically significant relationships:

- **Tree Inventory Density vs. Non-White Population Percentage:** Spearman ρ ≈ −0.27 (p < 0.001). Tracts with higher non-White population percentages tended to have fewer recorded municipal trees per square mile.
- **Trail Density vs. Population Density:** Spearman ρ ≈ +0.31 (p < 0.001). More densely populated tracts tended to have greater recorded recreational trail mileage per square mile.

Both relationships were statistically significant, although their strengths were relatively modest.

Most other tested relationships in the final correlation summary were weak or not statistically significant, suggesting that recorded greenspace distribution cannot be explained simply by household income or poverty.

### Potential Overlapping Disadvantages

Our exploratory screening identified **109 census tracts** where relatively low recorded greenspace overlapped with at least one socioeconomic disadvantage criterion.

| Study Area | Flagged Census Tracts |
|---|---:|
| Charlotte / Mecklenburg | 60 |
| Durham County | 15 |
| Raleigh / Wake | 34 |
| **Total** | **109** |

These tracts represent potential priorities for additional investigation rather than confirmed cases of unequal greenspace access.

## 3. Maps, Figures, and Outputs

The following outputs illustrate the project's main findings:

- [North Carolina Study Areas](outputs/maps/01_nc_study_areas.png)
- [Spearman Correlation Summary](outputs/maps/15_spearman_correlation_summary.png)
- [Greenspace Inventory Gaps](outputs/maps/14_inventory_gap_comparison.png)
- [Potential Overlapping Disadvantages](outputs/maps/13_potential_greenspace_disadvantages.png)
- [Potential Disadvantages Comparison](outputs/maps/16_potential_disadvantages_comparison.png)

Additional figures and statistical tables are available in the `outputs/` directory.

The final integrated spatial dataset is located in `data/processed/`.

## 4. Accuracy and Validation

We evaluated the correctness and consistency of our results through several validation procedures:

- **Geographic Identifiers:** All 603 census tracts were retained with unique GEOIDs and no unmatched economic or demographic tract records.
- **Spatial Validation:** All nine cleaned greenspace datasets were checked for invalid or missing geometries and standardized to EPSG:6542.
- **Overlapping Features:** Park polygons and recreational trail linework were checked for overlaps to reduce potential double-counting.
- **Tree Inventory Validation:** Suspicious coordinate locations and repeated point records were identified and examined.
- **Missing Data:** Incomplete socioeconomic information was documented rather than automatically replaced with zeros.
- **Export Verification:** The final integrated GeoPackage was reloaded and checked after export.

These checks support the internal consistency of our analysis, although they do not guarantee that the original municipal datasets provide complete geographic coverage.

## 5. Interpretation and Usefulness

Our results demonstrate how Python can integrate environmental and socioeconomic information to identify geographic patterns that would be difficult to evaluate using separate datasets.

The analysis revealed substantial differences in recorded greenspace infrastructure across the three study areas. Statistical relationships also varied depending on the infrastructure type and neighborhood characteristic being examined.

The exploratory screening provides a method for identifying census tracts where recorded greenspace disadvantages and socioeconomic concerns may overlap.

However, these associations and classifications should not be interpreted as proof of environmental injustice or direct differences in physical greenspace accessibility.

## 6. Limitations and Future Improvements

Several factors affect how our results should be interpreted:

- **Geographic Coverage:** Countywide census tracts were compared with primarily municipal greenspace inventories. Tracts without records may fall outside the inventories' geographic coverage.
- **Tree Inventory Completeness:** Municipal tree records do not represent total urban tree canopy coverage.
- **Accessibility:** Greenspace measurements within census tracts do not establish walking distance or actual accessibility to parks and trails.
- **Data Consistency:** Charlotte, Raleigh, and Durham use different inventory methods, classifications, and data collection practices.
- **Statistical Limitations:** Correlations describe associations rather than causation and may be influenced by geographic differences, missing data, and sample selection.

The most useful next improvement would be to incorporate verified municipal boundaries and pedestrian-network distances to park entrances and recreational trails.

This would allow future analyses to more directly evaluate residents' actual access to public greenspace.

## 7. Conclusion

Our Python workflow successfully integrated environmental, economic, and demographic information across **603 North Carolina census tracts**, producing validated spatial measurements, statistical comparisons, and geographic visualizations.

The analysis identified variation in recorded greenspace infrastructure, modest statistical relationships involving demographic composition and population density, and **109 census tracts** warranting additional investigation.

Overall, this project provides a reproducible framework for examining patterns in urban green infrastructure while recognizing the importance of geographic coverage, data completeness, and direct accessibility measurements when evaluating environmental equity.