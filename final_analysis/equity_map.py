
# ============================================================
# GREENSPACE EQUITY COMMAND-LINE MAPPING TOOL
# GEOG 592 Final Project
# ============================================================

# 1. Import libraries

import argparse
import pandas as pd
import geopandas as gpd
import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path
from matplotlib.patches import Rectangle, Patch


# 2. Define directories

final_dir = Path(__file__).resolve().parent
processed_dir = final_dir / "data/processed"
maps_dir = final_dir / "outputs/maps"

maps_dir.mkdir(parents=True, exist_ok=True)


# 3. Define reusable bivariate mapping function

def create_bivariate_map(
    data,
    greenspace_column,
    socioeconomic_column,
    greenspace_label,
    socioeconomic_label,
    title,
    filename
):

    cities = ["Charlotte", "Durham", "Raleigh"]

    # Preserve original dataset
    map_data = data.copy()

    # Identify greenspace inventory gaps
    inventory_flags = {
        "park_pct_tract": "no_recorded_parks",
        "trail_miles_sqmi": "no_recorded_trails",
        "tree_inventory_miles_sqmi": "no_recorded_trees"
    }

    flag = inventory_flags.get(greenspace_column)

    if flag is not None:
        map_data.loc[
            map_data[flag] == True,
            greenspace_column
        ] = np.nan

    # Define nine bivariate colors
    colors = {
        (0, 0): "#e8e8e8",
        (1, 0): "#ace4e4",
        (2, 0): "#5ac8c8",
        (0, 1): "#dfb0d6",
        (1, 1): "#a5add3",
        (2, 1): "#5698b9",
        (0, 2): "#be64ac",
        (1, 2): "#8c62aa",
        (2, 2): "#3b4994"
    }

    # Classify values into low, medium and high
    def classify(values):

        lower = values.quantile(1/3)
        upper = values.quantile(2/3)

        return pd.Series(
            np.select(
                [values <= lower, values <= upper],
                [0, 1],
                default=2
            ),
            index=values.index
        ).where(values.notna())

    # Create three map panels
    fig, axes = plt.subplots(1, 3, figsize=(16, 9))

    for ax, city in zip(axes, cities):

        city_data = map_data[
            map_data["City"] == city
        ].copy()

        # Classify indicators within each study area
        city_data["green_class"] = classify(
            city_data[greenspace_column]
        )

        city_data["social_class"] = classify(
            city_data[socioeconomic_column]
        )

        # Assign colors based on both classifications
        city_data["bivariate_color"] = [
            colors.get((g, s), "#bdbdbd")
            for g, s in zip(
                city_data["green_class"],
                city_data["social_class"]
            )
        ]

        # Plot census tracts
        city_data.plot(
            ax=ax,
            color=city_data["bivariate_color"],
            edgecolor="white",
            linewidth=0.2
        )

        ax.set_title(city, fontsize=14)
        ax.set_axis_off()

    # Adjust figure layout
    fig.subplots_adjust(
        bottom=0.40,
        top=0.88,
        wspace=0.05
    )

    # Create bivariate legend
    legend_ax = fig.add_axes(
        [0.43, 0.20, 0.14, 0.17]
    )

    for (g, s), color in colors.items():

        legend_ax.add_patch(
            Rectangle(
                (g, s), 1, 1,
                facecolor=color,
                edgecolor="white"
            )
        )

    legend_ax.set_xlim(0, 3)
    legend_ax.set_ylim(0, 3)
    legend_ax.set_aspect("equal")

    legend_ax.set_xticks([0.5, 1.5, 2.5])
    legend_ax.set_xticklabels(["Low", "Med", "High"])

    legend_ax.set_yticks([0.5, 1.5, 2.5])
    legend_ax.set_yticklabels(["Low", "Med", "High"])

    legend_ax.set_xlabel(
        greenspace_label,
        labelpad=8
    )

    legend_ax.set_ylabel(
        socioeconomic_label,
        labelpad=8
    )

    legend_ax.tick_params(length=0)

    for spine in legend_ax.spines.values():
        spine.set_visible(False)

    # Add missing-data legend
    fig.legend(
        handles=[
            Patch(
                facecolor="#bdbdbd",
                label="No recorded inventory or missing data"
            )
        ],
        loc="center right",
        bbox_to_anchor=(0.97, 0.28),
        frameon=False,
        fontsize=10
    )

    # Add figure title
    fig.suptitle(
        title,
        fontsize=18,
        fontweight="bold"
    )

    # Add classification explanation and data source
    fig.text(
        0.5, 0.035,
        "Classifications are relative to each study area.\n"
        "Source: 2024 ACS and municipal GIS datasets",
        ha="center",
        va="bottom",
        fontsize=10
    )

    # Export completed map
    fig.savefig(
        maps_dir / filename,
        dpi=300,
        bbox_inches="tight"
    )

    print(f"Map saved to: {maps_dir / filename}")

    # Display map
    plt.show()


# 4. Define command-line interface

def main():

    # Available greenspace indicators
    greenspace_options = {
        "parks": (
            "park_pct_tract",
            "Recorded Park Coverage"
        ),
        "trails": (
            "trail_miles_sqmi",
            "Recorded Trail Density"
        ),
        "trees": (
            "tree_inventory_miles_sqmi",
            "Recorded Tree Density"
        )
    }

    # Available socioeconomic and demographic indicators
    socioeconomic_options = {
        "poverty": (
            "poverty_rate",
            "Poverty Rate"
        ),
        "income": (
            "median_income",
            "Median Household Income"
        ),
        "unemployment": (
            "unemployment_rate",
            "Unemployment Rate"
        ),
        "population": (
            "population_density",
            "Population Density"
        ),
        "youth": (
            "pct_under18",
            "Population Under 18 (%)"
        ),
        "white": (
            "pct_white_nh",
            "Non-Hispanic White Population (%)"
        ),
        "black": (
            "pct_black_nh",
            "Non-Hispanic Black Population (%)"
        ),
        "asian": (
            "pct_asian_nh",
            "Non-Hispanic Asian Population (%)"
        ),
        "hispanic": (
            "pct_hispanic",
            "Hispanic Population (%)"
        )
    }

    # Create argument parser
    parser = argparse.ArgumentParser(
        description=(
            "Generate bivariate greenspace equity maps "
            "for Charlotte, Durham, and Raleigh."
        )
    )

    # Required greenspace argument
    parser.add_argument(
        "greenspace",
        choices=greenspace_options.keys(),
        help="Select a greenspace indicator."
    )

    # Required socioeconomic argument
    parser.add_argument(
        "socioeconomic",
        choices=socioeconomic_options.keys(),
        help="Select a socioeconomic or demographic indicator."
    )

    # Read arguments entered in the terminal
    args = parser.parse_args()

    # Retrieve selected columns and labels
    green_column, green_label = greenspace_options[
        args.greenspace
    ]

    social_column, social_label = socioeconomic_options[
        args.socioeconomic
    ]

    # Locate integrated spatial dataset
    data_path = (
        processed_dir /
        "complete_greenspace_equity_analysis.gpkg"
    )

    # Check that the dataset exists
    if not data_path.exists():
        parser.error(f"Dataset not found: {data_path}")

    # Load integrated spatial dataset
    equity_gdf = gpd.read_file(data_path)

    # Check required columns
    inventory_flags = {
        "park_pct_tract": "no_recorded_parks",
        "trail_miles_sqmi": "no_recorded_trails",
        "tree_inventory_miles_sqmi": "no_recorded_trees"
    }

    required_columns = [
        "City",
        green_column,
        social_column,
        inventory_flags[green_column]
    ]

    missing_columns = [
        column for column in required_columns
        if column not in equity_gdf.columns
    ]

    if missing_columns:
        parser.error(
            f"Missing dataset columns: {missing_columns}"
        )

    # Automatically generate map title
    title = (
        f"Bivariate Analysis of "
        f"{green_label} and {social_label}"
    )

    # Automatically generate output filename
    filename = (
        f"bivariate_{args.greenspace}_"
        f"{args.socioeconomic}.png"
    )

    print("Generating bivariate equity map...")
    print(f"Greenspace indicator: {green_label}")
    print(f"Socioeconomic indicator: {social_label}")

    # Execute reusable mapping function
    create_bivariate_map(
        equity_gdf,
        green_column,
        social_column,
        green_label,
        social_label,
        title,
        filename
    )


# 5. Execute script

if __name__ == "__main__":
    main()
