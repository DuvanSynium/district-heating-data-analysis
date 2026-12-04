# Sønderborg District Heating — Operational Data Analysis

**Synium Dynamics | Computational Science & Engineering**

## Overview

An automated engineering data analysis tool developed for the Sønderborg district heating case using operational data from 2019.

Link: https://zenodo.org/records/7972964?utm_source=chatgpt.com&preview_file=undefined

The project demonstrates how numerical computing, physical operating conditions and automated data processing can be combined to identify abnormal measurements and reduce manual engineering workloads.

## Dataset

The analysis covers seven district heating plants, with measurements recorded at 15-minute intervals throughout 2019.

- 35,040 measurement timestamps
- 22 data columns
- 245,280 plant-level temperature comparisons

## Functionality

- Automated missing-value detection
- Duplicate-row detection
- Physics-based temperature anomaly detection
- Identification of anomaly locations and associated plants
- Heat-load verification at anomaly timestamps
- Calculation of temperature discrepancies
- Automated Excel reporting

## Physical validation

Under normal heat-delivery conditions, the supply temperature is expected to exceed the return temperature.

The analysis identifies reversed temperature measurements and subsequently investigates whether the associated plant recorded a positive heat load.

## Results

| Inspection | Result |
|---|---:|
| Missing values | 0 |
| Duplicate rows | 0 |
| Reversed temperature measurements | 47 |
| Reversed measurements during positive heat load | 2 |

Both observations satisfying the combined conditions were identified in Plant 1.

These observations warrant further investigation but do not independently establish equipment or sensor failure.

## Installation

Install the required Python dependencies:

`pip install -r requirements.txt`

Download the dataset according to the instructions in the `data` directory.

## Execution

`python dh_analysis.py`

## Technologies

- Python
- NumPy
- pandas
- openpyxl

## About

Developed by Synium Dynamics as an independent demonstration of applied computational engineering and industrial data analysis.