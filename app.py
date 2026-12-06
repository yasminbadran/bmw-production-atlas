"""Serve the analytical views and a SQLite-backed data API."""
from contextlib import closing
from pathlib import Path
import csv
import io
import os
import sqlite3

from flask import Flask, Response, jsonify, render_template, request, send_from_directory
from seed_db import DB, seed

BASE = Path(__file__).resolve().parent
YEARS = (2022, 2023, 2024, 2025)
MARKET_SOURCE = "https://oica.net/wp-content/uploads/2026/04/sales-2025.pdf"
BRAND_SOURCES = {
    "DE": ("VDIK / KBA", "https://www.vdik.de/en/topics/automotive-market/passenger-car-market/"),
    "GB": ("SMMT", "https://www.smmt.co.uk/uk-new-car-market-breaches-two-million-as-almost-one-in-four-buyers-go-electric/"),
    "IT": ("UNRAE", "https://unrae.it/dati-statistici/immatricolazioni/7479/immatricolazioni-di-autovetture-per-marca-dicembre-2025"),
    "BR": ("Fenabrave", "https://www.fenabrave.org.br/portal/files/2025_12_02.pdf",
           "https://www.fenabrave.org.br/portal/files/2024_12_02.pdf"),
}
SALES_SOURCE = "https://www.press.bmwgroup.com/usa/article/attachment/T0454803EN_US/642131"
SOURCES = (
    ("Worldwide electrified deliveries · 2025 report, p. 77", "https://www.bmwgroup.com/en/report/2025/downloads/BMW-Group-Report-2025-en.pdf#page=77"),
    ("2022–2023 output · Report 2023, p. 106",
     "https://www.bmwgroup.com/en/report/2023/downloads/BMW-Group-Report-2023-en.pdf#page=106"),
    ("2024–2025 output · Report 2025, p. 61",
     "https://www.bmwgroup.com/en/report/2025/downloads/BMW-Group-Report-2025-en.pdf#page=61"),
    ("2025 model programme · Report 2025, p. 60",
     "https://www.bmwgroup.com/en/report/2025/downloads/BMW-Group-Report-2025-en.pdf#page=60"),
)


def create_app(db_path=DB):
    app = Flask(__name__)
    db_path = Path(db_path)
    if not db_path.exists():
        seed(db_path)

    def load_rows(plant=None):
        # Read production and models separately to avoid a many-to-many sum.
        with closing(sqlite3.connect(db_path)) as db:
            db.row_factory = sqlite3.Row
            sql = "SELECT id, plant, country FROM plants"
            args = ()
            if plant:
                sql += " WHERE id=?"
                args = (plant,)
            master = [dict(r) for r in db.execute(sql + " ORDER BY plant", args)]
            for row in master:
                row["units"] = {str(y): v for y, v in db.execute(
                    "SELECT year,units FROM production WHERE plant_id=? ORDER BY year", (row["id"],))}
                row["models"] = [m for (m,) in db.execute(
                    "SELECT model FROM models WHERE plant_id=? AND year=2025 ORDER BY model",
                    (row["id"],))]
            return master

    @app.get("/")
    def index():
        return render_template("index.html", sources=SOURCES, sales_source=SALES_SOURCE, market_source=MARKET_SOURCE, brand_sources=BRAND_SOURCES, brand_market_names={"DE":"Germany","GB":"United Kingdom","IT":"Italy","BR":"Brazil"})

    @app.get("/api/dashboard")
    def dashboard_data():
        plant = request.args.get("plant")
        rows = load_rows(plant)
        if plant and not rows:
            return jsonify(error="Unknown plant."), 404
        return jsonify(years=list(YEARS), model_year=2025, plants=rows)

    @app.get("/api/bmw-world")
    def bmw_world():
        return send_from_directory(BASE / "data", "bmw_world.json")

    @app.get("/api/vehicles")
    def vehicle_data():
        # Loaded only when the Vehicle insights tab is opened.
        with closing(sqlite3.connect(db_path)) as db:
            db.row_factory = sqlite3.Row
            sales = [dict(r) for r in db.execute(
                "SELECT series, year, units FROM vehicle_sales ORDER BY year, units DESC, series")]
            performance = [dict(r) for r in db.execute(
                "SELECT trim, seconds, source FROM vehicle_performance ORDER BY seconds, trim")]
        return jsonify(sales=sales, performance=performance)

    @app.get("/api/markets")
    def markets_data():
        with closing(sqlite3.connect(db_path)) as db:
            db.row_factory = sqlite3.Row
            sources = {code: {"name": row[0], "2025": row[1],
                              "2024": row[2] if len(row) == 3 else row[1]}
                       for code, row in BRAND_SOURCES.items()}
            return jsonify(
                markets=[dict(r) for r in db.execute("SELECT * FROM market_volumes ORDER BY name, year")],
                passenger=[dict(r) for r in db.execute("SELECT * FROM market_passenger_totals")],
                brands=[dict(r) for r in db.execute("SELECT * FROM market_brands ORDER BY units DESC, brand")],
                marketSource=MARKET_SOURCE, sources=sources,
            )

    @app.get("/api/production.csv")
    def production_csv():
        buf = io.StringIO(newline="")
        writer = csv.writer(buf)
        writer.writerow(["plant", "country", "year", "vehicles_produced"])
        for r in load_rows():
            writer.writerows((r["plant"], r["country"], yr, r["units"][str(yr)]) for yr in YEARS)
        return Response(buf.getvalue(), mimetype="text/csv",
                        headers={"Content-Disposition": 'attachment; filename="bmw-production.csv"'})

    @app.get("/download/market-volumes")
    def market_volumes_download():
        return send_from_directory(BASE / "data", "market_volumes.csv", as_attachment=True)

    @app.get("/download/source")
    def download_source():
        return send_from_directory(BASE / "downloads", "BMW_App_Source.zip", as_attachment=True)

    @app.get("/healthz")
    def health():
        return jsonify(status="ok", plants=len(load_rows()))

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host=os.getenv("HOST", "127.0.0.1"), port=int(os.getenv("PORT", "8000")))
