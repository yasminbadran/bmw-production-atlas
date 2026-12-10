# BMW Group Production Atlas | DSAI 203

An interactive dashboard for a production planner who needs to compare factory output, see how it changes over time, and find where specific models are made.

Academic project by **Yasmin Badran** for Data Integration and Visualization at Zewail City. Not affiliated with BMW Group.

[Open the live dashboard](https://yasminbadran.pythonanywhere.com/) · [Explore the data sources](https://yasminbadran.pythonanywhere.com/#sources)

## Try it

Open **Plant Comparisons**, select Spartanburg and Regensburg, and compare their annual output from 2022 to 2025. Then open the data table to see the exact figures behind the charts.

## What the dashboard answers

| Section | Question |
| --- | --- |
| Overview | Which countries account for the output of the tracked plants, and how have BMW Group deliveries changed? |
| Plant Comparisons | Which of the 10 tracked plants produced the most, and how did individual plants change year over year? |
| Vehicles | How do production and deliveries compare across BMW Group brands? Which BMW model series sold most in the U.S.? |
| Global Markets | How large are selected national markets, and where did BMW Group deliveries grow or decline? |
| Model Finder | Which plants were listed for a particular model in BMW's 2025 production programmes? |

## How it works

**Published data → CSV files → SQLite → Flask → amCharts 5**

The factory dataset covers **10 plants in 6 countries from 2022 to 2025**. It is a selected set of plants, not all BMW Group production. Factory output, customer deliveries, sales and registrations are shown as separate measures. The Model Finder shows where models are listed, not how many units of each model were built.

## Run locally

Use the **complete project folder**. This GitHub copy does not yet include all the folders needed to run or test the app.

1. Extract the full project archive. On Windows, run `START_WINDOWS.cmd` with Python 3.10 or newer installed. The first run needs internet access to install dependencies.
2. Open [http://127.0.0.1:8000](http://127.0.0.1:8000) and leave the command window open.
3. For manual setup, see [how_to_run.doc](how_to_run.doc). To run the tests from the full project folder after installing dependencies, use `python -m unittest discover -s tests -v`.
