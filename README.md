# BMW Group Production Atlas 

An interactive dashboard for exploring vehicle production, customer deliveries, and automotive markets. Academic project by Yasmin Badran. Not affiliated with BMW Group.

[Open the live dashboard](https://yasminbadran.pythonanywhere.com/)

## Dashboard sections

- **Overview:** Country-level factory output, worldwide delivery history, and a 2024–2025 comparison of all-electric and plug-in hybrid deliveries.
- **Plant comparisons:** Filter selected factories by plant and year, compare annual output, and inspect the underlying production figures.
- **Vehicles:** Compare worldwide production and deliveries by brand, then explore U.S. BMW model-series sales and selected 0–60 mph figures. The U.S. filters are in the expandable ranking section.
- **Global Markets:** Explore national new-vehicle market totals on an interactive globe and compare BMW Group deliveries across selected regions and countries.
- **Model finder:** Search the published 2025 factory programmes. Listings show which plants cover a model, not how many units they produced.
- **Data sources:** Find source links, definitions, and downloadable data and code.

## Run locally

1. Download or clone this repository. If you downloaded a ZIP, extract it first.
2. On Windows, run `START_WINDOWS.cmd`. The first run requires Python 3.10+ and an internet connection to install dependencies.
3. Open http://127.0.0.1:8000 and keep the command window open. See [`how_to_run.doc`](how_to_run.doc) for manual setup.

## Data and tests

Built with Flask, SQLite, and amCharts 5. Source tables and calculation notes are listed in [`data/SOURCES.md`](data/SOURCES.md). Factory output, customer deliveries, sales, and registrations are separate measures.

Run `python -m unittest discover -s tests -v` to test the application after installing its dependencies.
