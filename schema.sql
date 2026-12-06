PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS plants (
    id TEXT PRIMARY KEY, plant TEXT NOT NULL UNIQUE, country TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS production (
    plant_id TEXT NOT NULL REFERENCES plants(id), year INTEGER NOT NULL,
    units INTEGER NOT NULL CHECK(units >= 0), PRIMARY KEY (plant_id, year)
);
CREATE TABLE IF NOT EXISTS models (
    plant_id TEXT NOT NULL REFERENCES plants(id), year INTEGER NOT NULL,
    model TEXT NOT NULL, PRIMARY KEY (plant_id, year, model)
);
-- Market sales rows and specific trim performance are intentionally unrelated
-- to plant output and to one another: geography, granularity and units differ.
CREATE TABLE IF NOT EXISTS vehicle_sales (
    series TEXT NOT NULL, year INTEGER NOT NULL, units INTEGER NOT NULL CHECK(units >= 0),
    PRIMARY KEY (series, year)
);
CREATE TABLE IF NOT EXISTS vehicle_performance (
    trim TEXT PRIMARY KEY, seconds REAL NOT NULL CHECK(seconds > 0), source TEXT NOT NULL
);
-- OICA covers all vehicle types. National brand tables cover passenger cars only.
CREATE TABLE IF NOT EXISTS market_volumes (
    market TEXT NOT NULL, name TEXT NOT NULL, year INTEGER NOT NULL,
    units INTEGER NOT NULL CHECK(units >= 0), PRIMARY KEY (market, year)
);
CREATE TABLE IF NOT EXISTS market_passenger_totals (
    market TEXT NOT NULL, year INTEGER NOT NULL, units INTEGER NOT NULL CHECK(units > 0),
    PRIMARY KEY (market, year), FOREIGN KEY (market, year) REFERENCES market_volumes(market, year)
);
CREATE TABLE IF NOT EXISTS market_brands (
    market TEXT NOT NULL, year INTEGER NOT NULL, brand TEXT NOT NULL,
    units INTEGER NOT NULL CHECK(units >= 0), PRIMARY KEY (market, year, brand),
    FOREIGN KEY (market, year) REFERENCES market_passenger_totals(market, year)
);
