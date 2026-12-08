# Nairobi Water rota map

An interactive map and dashboard of Nairobi City Water & Sewerage Company's **Equitable Water Distribution Programme, effective 9 December 2026**.

**Live page:** https://vanskiew.github.io/nairobi-water-rota/

## What it shows

- Every line of the notice (291 areas) placed in its IEBC ward, with a week scrubber showing which areas are scheduled to have water at any hour.
- Weekly supply hours and the longest dry spell for each area.
- A comparison with the June 2025 programme: residential lines lost about 42% of their scheduled hours, institutional lines about 8%.
- Population-weighted figures using the 2019 census (11 Nairobi sub-counties), with census water-source, housing and asset indicators.
- The regulator's measured performance for Nairobi in 2024/25 (WASREB *Impact 18*).

## Reading the schedule

The notice's "Day and time" column is the window when an area is **supplied**. Outside those windows, taps should be expected to be dry. CBD and Dunga Road get full supply Monday 8am to Thursday 4pm and low pressure for the rest of the week.

## Data

| File | Contents |
|---|---|
| `data/p1.txt`, `data/p2.txt` | December 2026 notice, transcribed line by line. Format: `region\|zone\|area\|schedule\|location key\|note` |
| `data/june2025.txt` | June 2025 schedule matched to each December 2026 line (by row number) |
| `data/schedule.csv` | Final table: hours per week, dry spell, ward, constituency, census sub-county, June 2025 schedule and hours |
| `data/census.json` | Sub-county population (2019) and census indicators, with the weighted summary |
| `data/wards.geojson` | Simplified Nairobi ward boundaries |

## Method and limits

- Each supply window was converted to half-hour slots over a Monday-to-Sunday week.
- Ambiguous lines (for example a window that ends before it starts) are flagged in the `note` column, along with how each was read.
- The June 2025 PDF was read area by area by an automated reader rather than transcribed by hand. Treat single-line changes with some caution.
- The census publishes population only to sub-county level. Each line is assumed to serve an equal share of its sub-county's residents. The Kasarani/Njiru split is the closest fit to ward boundaries, not an official mapping.
- Map positions are neighbourhood-level, not street-level.
- Hours are not litres: pressure, elevation and household storage all change what people actually get.

## Sources

- Nairobi City Water & Sewerage Co., Equitable Water Distribution Programme (December 2026 public notice; June 2025 PDF)
- Kenya National Bureau of Statistics, 2019 Kenya Population and Housing Census (via the `rKenyaCensus` package)
- Ward boundaries: `tigawanna/kenya_wards_geojson_data`
- WASREB, *Impact 18* (June 2026)

Corrections are welcome as issues. For questions about your own area's supply, Nairobi Water's toll-free line is 0800 724 366.
