# Project 02 · Device sensor EDA

## Problem and objectives

Explore sensor readings from three synthetic sites. Find missingness, trends and
between-site differences while preserving raw values. Practice Pandas summaries,
Matplotlib/Seaborn charts, units and cautious interpretation.

## Dataset and dictionary

`datasets/raw/device_readings.csv` has 24 generated observations. `device_id` is
a sensor identifier, `day` is day index, `temperature_c` is Celsius,
`humidity_pct` is percent and `site` is a categorical location. Two temperature
values are intentionally missing.

## Structure and steps

Run `python projects/02_exploratory_data_analysis/eda.py`. It reports types,
missingness and group summaries, then writes figures to ignored
`datasets/processed/`.

## Evaluation and deliverables

Submit a schema/missingness table, temperature-by-site chart, time-series chart,
and three observations with evidence. Check that all 24 records remain represented.

## Pitfalls and extensions

Small groups make uncertainty large; two sensors are not replicates of a population.
Do not silently impute raw files. Extension: bootstrap a site median or flag
potential sensor drift.

