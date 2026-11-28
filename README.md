# SpaceX Data Science Capstone
Emilio Manuel Esquivel Quiñonez — Software Engineering and Emerging Technologies.

## Evidence
- `SpaceX_SQL_executed.ipynb`: ten executed SQL queries using `Spacex.csv`, supplied from the IBM lab.
- `SpaceX_Folium.ipynb`: notebook executed in Skills Network, output identifies the official IBM geographic dataset (56 records). Approximate reference coordinates for proximity analysis.
- `spacex-dash-app.py`: dashboard run in Skills Network. Download the official `spacex_launch_dash.csv` from the course and place it alongside the script; it is not included here because the original downloaded file has not been supplied.
- `SpaceX_EDA_reproduced.ipynb` and `SpaceX_ML_reproduced.ipynb`: reproductions, not original course notebooks. `analysis_data.csv` contains transcribed historical data from https://raw.githubusercontent.com/rampal-punia/IBM-DS-Capstone-Project-SpaceX/master/dataset_part_2.csv (payload rounded, landing pad aliases). `model_results.json` records the prior reproduction.

The original API collection, web scraping and wrangling notebooks are not included; they must be supplied separately.

Run Dash with `python -m pip install pandas dash` and `python spacex-dash-app.py`.
