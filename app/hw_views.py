# Tharathep Aiamsakunnil (Garfield)
# 680510714
# Sec002

import json
from urllib.request import urlopen
from flask import jsonify, render_template
from app import app
from datetime import datetime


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


@app.route('/hw03/prcp')
def hw03_prcp():
    url_hw03 = "https://historical-forecast-api.open-meteo.com/v1/forecast?latitude=7.0084&longitude=100.4767&start_date=2025-11-01&end_date=2025-12-07&daily=precipitation_sum&timezone=Asia%2FBangkok"
    response_hw03 = read_web_page(url_hw03)
    
    data_time = json.loads(response_hw03)["daily"]["time"]
    data_sum = json.loads(response_hw03)["daily"]["precipitation_sum"]

    day = {}
    temp = []
    data_month = []
    arrow_temp = ""

    for date in range(len(data_time)):
        date_object = datetime.strptime(data_time[date], '%Y-%m-%d')
        day_of_week = date_object.strftime('%a')[:2]
        month = date_object.strptime(data_time[date][5:7], '%m').strftime("%b")
        if date != 0:
            if data_sum[date] < data_sum[date - 1]:
                arrow_temp = "↓"
            elif data_sum[date] > data_sum[date - 1]:
                arrow_temp = "↑"
            elif data_sum[date] == data_sum[date - 1]:
                arrow_temp = "↔"
            else:
                arrow_temp = " "

        temp = [month, data_time[date][:4]]
        if month not in day.keys():
            day[month] = [(data_time[date][8:], day_of_week, arrow_temp, data_sum[date])]
        else:
            day[month].append([data_time[date][8:], day_of_week, arrow_temp, data_sum[date]])
        
        if(temp not in data_month):
            data_month.append(temp)

    #return jsonify(data_month, day)
    return render_template('lab03/hw03_prcp.html', data=day, data_month=data_month)
