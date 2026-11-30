# How Temperature Affects Energy Consumption for ICE, HEV, and PHEV vehicles

This project uses the Extended Vehicle Energy Dataset(eVED) to answer the following questions: 

-  How does energy consumption per km change at low temperatures for internal combustion engine (ICE), hybrid (HEV), and plug-in hybrid (PHEV) vehicles, and which type is most affected?

- Can polynomial regression or a random forest predict energy consumption per km for
a trip better than a basic linear regressor for ICE, HEV, and PHEV Vehicles?

- Which factors (temperature, speed, etc.) are the most important for energy consumption predictions for ICE, HEV, and PHEV Vehicles?

## Requirements 
- Python 3.14. 
- Java 17(for Spark 4).
- At least 8 GB of RAM for Spark.
- Roughly 6 GB of free disk space for the raw data from eVED. 
- WSL, Mac(Not tested), or a native Linux distribution. 

## Setup 
```bash
git clone https://github.com/JessePS120/CS523Project.git
cd CS523Project
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install jupyter 
``` 

## Downloading The Data 

The data for eVED is too large to be included in this repostiory. As such, you will need to download it yourself. 

- Download the eVED weekly trip files (`eVED_YYMMDD_week.csv`, 54 files) from the [eVED repository](https://github.com/zhangsl2013/eVED) and put them in a folder named `eVED/` in the root of this project. 

- Download the two static vehicle files, `VED_Static_Data_ICE&HEV.xlsx` and `VED_Static_Data_PHEV&EV.xlsx`, from the [original VED repository](https://github.com/gsoh/VED), and put them in the root of this project. These files provide metadata. 

## Running 

**Download weather data** (you only need to do this once to get the data from Meteostat. The data will be saved under the data folder):
   ```bash
   python3 download_weather.py
   ```
   This creates `data/ann_arbor_hourly_temp.csv`.

- NOTE: Before proceeding make sure that Jupyter notebook is using your venv as the python kernel. 
- NOTE: Any figures generated are saved to Documents/figures/. 

**Preprocess the data:** run all cells in `preprocess_data.ipynb`. This will save the preprocessed data to a parquet under the data folder. 

**RQ1 analysis:** run all cells in `analysis.ipynb`.

**RQ2 and RQ3 machine learning models:** run all cells in `prediction.ipynb`.

Any steps that require random numbers use 42 as the seed. 

## Acknowledgments/Data Sources

The vehicle data used in this project comes from eVED which is built on VED and uses the Apache 2.0 license. 

- Geunseob Oh, David J. Leblanc, and Huei Peng. Vehicle energy dataset (ved), a large-scale
dataset for vehicle energy consumption research. IEEE Transactions on Intelligent Transportation Systems, 23(4):3302–3312, 2022.

- Shiliang Zhang, Dyako Fatih, Fahmi Abdulqadir, Tobias Schwarz, and Xuehui Ma. Extended
vehicle energy dataset (eved): An enhanced large-scale dataset for vehicle energy consumption
analysis. In 2025 IEEE 101st Vehicular Technology Conference (VTC2025-Spring), pages 01–07, 2025.

Temperature data which is used to replace the vehicle temperature sensor data comes from Meteostat. Hourly air temperatures were used from the Ann Arbor airport(KARB0) using the [Meteostat Python library](https://github.com/meteostat/meteostat) (version 2.1.5, MIT License). Weather data provided by Meteostat and its data providers is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We modified the data returned by Meteostat using interpolation to calculate the values for a few missing temperatures. 

