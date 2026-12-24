# GeoWater: GeoAI for Flood Forecasting and Resilience

Prototype web dashboard for flood and drought monitoring in arid watersheds of Saudi Arabia.
Developed by **Asep Hidayatulloh**.

> **Status: demonstration prototype.** Not an operational warning system. Do not use it for decisions.

![Wadi Ibrahim sample zones](images/wadi_ibrahim_zones.png)

## Features
- Flood and drought monitoring views
- Climate change scenarios to 2100 (SSP1-2.6, SSP2-4.5, SSP5-8.5)
- Flood forecasting, resilience and decision support views

## What is real and what is simulated
| Content | Status |
|---|---|
| Province boundaries, cities | Natural Earth |
| Wadi Ibrahim inundation map (200-year return period, current climate) | Author's previous research |
| Rainfall, discharge, forecasts, drought indices | Simulated |
| Climate scenario curves | Illustrative, not downloaded CMIP6 data |
| Exposure, vulnerability, priority scores | Simulated |

The LSTM and Ridge scores shown in the dashboard come from synthetic data, and the training code is not part of this repository.

## Run
Open `index.html` in a browser (internet connection needed for libraries and basemaps).

SPI tool (standalone, not yet connected to the dashboard):

    pip install -r requirements.txt
    python scripts/spi.py rainfall.csv --scale 3 --out spi3.csv

## Planned work
Real rainfall and discharge data, pre-training with Caravan, HEC-HMS/HEC-RAS comparison, and bias-corrected CMIP6.

## Credits
React, Leaflet, Natural Earth, and Esri basemaps (see on-map attribution).
