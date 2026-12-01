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
data_json = json.loads(response)


@app.route('/weather')
def hw01_localweather():
    return jsonify(data_json)

@app.route('/app/weather')
def api_weather():
    return app.send_static_file('hw01_localweather.html')

