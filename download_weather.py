import os
from datetime import datetime
import meteostat

WEATHER_FILE = "data/ann_arbor_hourly_temp.csv"

#KARB0 is the Ann Arbor airport weather station. 
#The dates cover the whole eVED dataset which is 2017-11-01 to 2018-11-07 plus a few extra days just for safety. 
#Source: Meteostat and its data providers
weather = meteostat.hourly("KARB0", datetime(2017, 11, 1), datetime(2018, 11, 10), timezone = "UTC", parameters = [meteostat.Parameter.TEMP]).fetch()
os.makedirs("data", exist_ok = True)
weather.to_csv(WEATHER_FILE)
print("Saved weather data to data directory")