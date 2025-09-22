import requests
import datetime

LAT = "54.357366"
LON = "-2.909839"

url = f"https://api.open-meteo.com/v1/forecast?latitude={LAT}&longitude={LON}&hourly=temperature_2m,precipitation,wind_speed_10m&past_days=1&forecast_days=1&models=ukmo_seamless"
response = requests.get(url)
data = response.json()

# print("Welcome to the Weather App!")

print(data)

# This wont work lol
times = list(map(lambda x: datetime.datetime(x),data["hourly"]["time"]))

hours_precip = zip(data["hourly"]["time"], data["hourly"]["precipitation"])

will_rain = False
for (time, precip) in hours_precip:
    if precip > 0:
        next_rain = time
        print(f"Will rain at {time}")
        break
if will_rain:
    print("Don't forget your umbrella!")
else:
    print("Enjoy the weather!")
