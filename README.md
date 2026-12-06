# BMW Group Production Atlas | Glass Edition
Academic project by Yasmin Badran. Not affiliated with BMW Group.

Standalone portfolio edition. The submission V6 and its PDF are separate
and have not been modified. This source build is separate from the version submitted on Moodle.

## Run
Extract the entire folder, then run START_WINDOWS.cmd on Windows. The first
run needs Python 3.10+ and internet access to install dependencies. Open
http://127.0.0.1:8000 and leave the command window running. If another edition
is running on port 8000, stop it with Ctrl+C before opening this one.
For manual instructions and deployment, open how_to_run.doc.

## Dashboard sections
- Overview: country-level production, worldwide delivery history, and all-electric versus plug-in hybrid deliveries.
- Plant comparisons: factory history, focus-year snapshot and concentration; exact values are in an expandable table.
- Vehicles: worldwide production versus deliveries by brand; U.S. model-series sales and trim acceleration are explicitly separated.
- Global Markets: all-brand national market size, BMW Group regional delivery composition and national delivery growth.
- Model finder: searchable 2025 production programmes, not model quantities.
- Data sources: links, definitions, and the downloadable application.

## Data and verification
Flask serves the dashboard, with SQLite for the selected factory dataset.
See data/SOURCES.md for coverage and original table references.
Run `python -m unittest discover -s tests -v` after installing dependencies.
Compare production, customer deliveries, sales and registrations only within
their stated definitions; none are interchangeable.

## Remote hosting
The demo was verified on a local HTTP server. Deployment files are included:
Procfile and render.yaml (Render), wsgi_pythonanywhere.py (PythonAnywhere),
Dockerfile, gunicorn in requirements.txt, and a /healthz endpoint.
how_to_run.doc has the step-by-step instructions and a four-point check from
a second device. The public link is not bundled: deploy it from your own
account, then verify /healthz and /api/dashboard through the host's URL.

## Motion and styling
- Warm translucent glass, the left-side navigation, and an
  original showroom wallpaper. Layout reference: CodeXr UI Glassy Dashboard v2.
- Panels enter quickly on navigation. The decorative wallpaper is static.
- Hovering or tapping a bar highlights the single mark and displays a precise
  readout without changing the figure's scale or moving the card. Reduced-motion
  users retain the readout and highlight without decorative motion.

## Glass Lite update
- Open Vehicles to rank U.S. annual sales for all 19 reported BMW series in
  2024 and 2025, or compare 0–60 mph times for 14 selected 2025 configurations.
  Use Rank by to reverse either ranking. The data table includes source links.
- The API reads two separate SQLite tables populated from documented CSVs.
- Removed always-on motion and live glass blur. Charts are created only for the
  active view and disposed on navigation; the JavaScript chart library and
  vehicle data are fetched only where used. Short page entrances and single-bar
  feedback remain.
- This portfolio edition does not replace the V6 submission.

## Global Markets
Choose Markets in the left menu. Click a country or use the Market selector.
Switch between 2024 and 2025. The map reports OICA total new-vehicle volume
for 57 separately listed markets; gray areas are not zero.
Germany, the United Kingdom, Italy and Brazil also have an interactive amCharts
brand ranking, based on local passenger-car registrations. Expand the chart's
table for counts, shares and changes. Sources and denominator definitions are
listed in data/SOURCES.md. Other markets show totals only where reported.

