# BMW Group Production Atlas

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-Web-000000?logo=flask) ![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite) ![amCharts](https://img.shields.io/badge/amCharts-5-2878C8)

An interactive automotive analytics platform for exploring factory production, vehicle deliveries, model programmes and global markets. Built for production planners and analysts who need to compare historical figures and investigate differences across factories and markets.

Academic project for **DSAI 203 — Data Integration and Visualization**, Fall 2026, Zewail City of Science, Technology and Innovation, by **Yasmin Badran**. Not affiliated with BMW Group.

**[Live dashboard](https://yasminbadran.pythonanywhere.com/#overview)** · [Data sources](https://yasminbadran.pythonanywhere.com/#sources) · [Download complete source](https://yasminbadran.pythonanywhere.com/download/source)

## Contents

- [Features](#features)
- [Data integration](#data-integration)
- [Database design](#database-design)
- [Architecture](#architecture)
- [Visual analytics](#visual-analytics)
- [Getting started](#getting-started)
- [Testing](#testing)
- [Project structure](#project-structure)
- [Documentation](#documentation)
- [Limitations](#limitations)
- [Author](#author)

## Features

| Dashboard section | Functionality |
| --- | --- |
| Overview | Country-level factory output, worldwide delivery history and electrified vehicle deliveries. |
| Plant Comparisons | Compare selected factories and annual production from 2022 to 2025; inspect exact figures in a data table. |
| Vehicles | Explore brand production and deliveries, U.S. BMW model-series sales and selected acceleration figures. |
| Global Markets | Explore national new-vehicle market sizes and BMW Group delivery comparisons. |
| Model Finder | Search published 2025 factory programmes. |
| Data Sources | Review definitions, original publications and downloadable data. |

**Try it:** select Spartanburg and Regensburg in Plant Comparisons, compare their annual output and open the underlying data table.

## Data integration

| Dataset | Source / scope |
| --- | --- |
| Factory production | [BMW Group Report 2023](https://www.bmwgroup.com/en/report/2023/downloads/BMW-Group-Report-2023-en.pdf#page=106) and [2025](https://www.bmwgroup.com/en/report/2025/downloads/BMW-Group-Report-2025-en.pdf#page=61); 10 tracked plants in 6 countries, 2022–2025 |
| Factory model programmes | [BMW Group Report 2025, p. 60](https://www.bmwgroup.com/en/report/2025/downloads/BMW-Group-Report-2025-en.pdf#page=60) |
| Electrified deliveries | [BMW Group Report 2025, p. 77](https://www.bmwgroup.com/en/report/2025/downloads/BMW-Group-Report-2025-en.pdf#page=77) |
| U.S. model sales | [BMW of North America](https://www.press.bmwgroup.com/usa/article/attachment/T0454803EN_US/642131) |
| National vehicle market volumes | [OICA](https://oica.net/wp-content/uploads/2026/04/sales-2025.pdf) |
| National passenger-car brands | VDIK/KBA, SMMT, UNRAE and Fenabrave |

CSV data is loaded into SQLite through the initialization script. Worldwide BMW data is also served from a JSON file. The application reads plant production and model listings separately to prevent duplicated production totals.

## Database design

The checked-in [schema](schema.sql) defines **8 tables**, **4 foreign-key relationships** and primary-key and CHECK constraints.

| Table | Grain / purpose |
| --- | --- |
| plants | One row per factory |
| production | Factory and year; units produced |
| models | Factory, year and model programme |
| vehicle_sales | Model series and year |
| vehicle_performance | Specific trim; acceleration and source |
| market_volumes | Market and year; all vehicle types |
| market_passenger_totals | Market and year; passenger-car totals |
| market_brands | Market, year and brand; passenger-car units |

<details>
<summary>Entity relationship diagram</summary>

```mermaid
erDiagram
    plants ||--o{ production : records
    plants ||--o{ models : lists
    market_volumes ||--o| market_passenger_totals : contains
    market_passenger_totals ||--o{ market_brands : includes
    vehicle_sales {
      string series PK
      int year PK
      int units
    }
    vehicle_performance {
      string trim PK
      float seconds
      string source
    }
```

</details>

## Architecture

```mermaid
flowchart LR
    A[Published sources] --> B[CSV datasets]
    B --> C[seed_db.py]
    C --> D[(SQLite)]
    D --> E[Flask application]
    J[Worldwide JSON] --> E
    E --> F[REST API and HTML]
    F --> G[Browser dashboard]
    G --> H[amCharts 5]
    G --> I[Filters and model search]
```

| API endpoint | Purpose |
| --- | --- |
| /api/dashboard | Plant production and model programmes; optional plant filter |
| /api/bmw-world | Worldwide BMW data |
| /api/vehicles | Model-series sales and acceleration records |
| /api/markets | Market volumes, passenger totals and brand records |
| /api/production.csv | Export production records |
| /download/market-volumes | Download market dataset |
| /download/source | Download full application archive |
| /healthz | Application health and plant count |

## Visual analytics

| Analysis | Business question |
| --- | --- |
| Country output | Where is output concentrated among tracked plants? |
| Historical deliveries | How have worldwide customer deliveries changed? |
| Electrification | How do BEV and PHEV deliveries compare? |
| Plant comparisons | Which factories produced most, and how did output change? |
| Brand comparison | How do production and deliveries differ by brand? |
| U.S. model sales | Which BMW model series sold most in the U.S.? |
| Market globe | How large are national automotive markets? |
| Delivery comparisons | Where did BMW Group deliveries grow or decline? |

## Getting started

### Requirements

- Python 3.10 or newer
- Internet access for initial dependency installation and external chart resources
- Complete application archive

This repository currently contains the main backend and deployment files, but not all data, templates, static assets or tests. Use the [complete source archive](https://yasminbadran.pythonanywhere.com/download/source) served by the application.

### Windows

Extract the archive and execute:

```cmd
START_WINDOWS.cmd
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). Keep the command window running.

### Manual setup

```bash
python -m pip install -r requirements.txt
python app.py
```

See [how_to_run.doc](how_to_run.doc) for installation and deployment details.

## Testing

From the complete project directory:

```bash
python -m unittest discover -s tests -v
```

The application exposes a health endpoint at [/healthz](https://yasminbadran.pythonanywhere.com/healthz). Test results and CI status have not been independently verified for this repository revision.

## Project structure

| Path | Contents |
| --- | --- |
| [app.py](app.py) | Flask routes and data API |
| [schema.sql](schema.sql) | SQLite schema |
| [seed_db.py](seed_db.py) | Database initialization |
| [requirements.txt](requirements.txt) | Python dependencies |
| [START_WINDOWS.cmd](START_WINDOWS.cmd) | Windows launcher |
| [START_HERE.txt](START_HERE.txt) | Quick-start instructions |
| [how_to_run.doc](how_to_run.doc) | Operating guide |
| [Dockerfile](Dockerfile) | Container configuration |
| [Procfile](Procfile) | Process entry point |
| [render.yaml](render.yaml) | Render deployment configuration |
| [wsgi_pythonanywhere.py](wsgi_pythonanywhere.py) | PythonAnywhere entry point |
| [make_source_zip.py](make_source_zip.py) | Source archive utility |

## Documentation

| Resource | Contents |
| --- | --- |
| [Live dashboard](https://yasminbadran.pythonanywhere.com/) | Interactive application |
| [Data sources](https://yasminbadran.pythonanywhere.com/#sources) | Source references and definitions |
| [Complete source](https://yasminbadran.pythonanywhere.com/download/source) | Application archive |
| [Run guide](how_to_run.doc) | Installation instructions |

## Limitations

The factory dataset represents selected plants, not all BMW Group production. Production, deliveries, sales and registrations are separate measures. Model programme listings identify factories associated with a model, not the quantity of each model produced.

## Author

**Yasmin Badran** — DSAI 203, Fall 2026, Zewail City.
