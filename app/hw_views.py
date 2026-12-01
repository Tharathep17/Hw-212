# Tharathep Aiamsakunnil (Garfield)
# 680510714
# Sec002

import json
from urllib.request import urlopen
from flask import jsonify
from app import app


def read_web_page(url):
    assert url.startswith("https://")
    with urlopen(url) as res:
        return res.read()

url = "https://air-quality-api.open-meteo.com/v1/air-quality?latitude=18.8037949&longitude=98.9499454&hourly=pm10,pm2_5,us_aqi&current=us_aqi,pm10,pm2_5&timezone=Asia%2FBangkok"
response = read_web_page(url)
data_json_current = json.loads(response)["current"]
data_json_time = json.loads(response)["hourly"]["time"]
data_json_aqi = json.loads(response)["hourly"]["us_aqi"]
data_json_pm10 = json.loads(response)["hourly"]["pm10"]
data_json_pm25 = json.loads(response)["hourly"]["pm2_5"]

res_curr = {}
for key, value in data_json_current.items():
    if key == "interval":
        continue
    else:
        key = key.upper()
        res_curr[key] = value

time = res_curr["TIME"]
aqi = res_curr["US_AQI"]
pm10 = res_curr["PM10"]
pm25 = res_curr["PM2_5"]
count = 0
res_next = {}

for i in data_json_aqi:
    count += 1
    if aqi == i:
        res_next["AQI_US"] = data_json_aqi[count + 1]
        break
    
count = 0

for j in data_json_pm10:
    count += 1
    if pm10 == j:
        res_next["PM10"] = data_json_pm10[count + 1]
        break
count = 0

for k in data_json_pm25:
    count += 1
    if pm25 == k:
        res_next["PM2.5"] = data_json_pm25[count + 1]
        break
count = 0

for l in data_json_time:
    count += 1
    if time == l:
        res_next["TIME"] = data_json_time[count + 1]
        break

@app.route('/weather')
def hw01_localweather():
    return jsonify(res_curr)

@app.route('/app/weather')
def api_weather():
    return app.send_static_file('hw01_localweather.html')

