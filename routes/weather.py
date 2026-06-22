from flask import Blueprint, render_template, request
from flask_login import login_required
import urllib.request
import json

weather_bp = Blueprint('weather', __name__)

@weather_bp.route('/weather')
@login_required
def index():
    city = request.args.get('city', 'Ludhiana')
    weather_data = None
    error = None
    try:
        url = f"https://wttr.in/{city}?format=j1"
        req = urllib.request.Request(url, headers={'User-Agent': 'AgroManager/1.0'})
        with urllib.request.urlopen(req, timeout=5) as response:
            data = json.loads(response.read().decode())
            current = data['current_condition'][0]
            weather_data = {
                'city': city,
                'temp_c': current['temp_C'],
                'feels_like': current['FeelsLikeC'],
                'humidity': current['humidity'],
                'wind_kmph': current['windspeedKmph'],
                'description': current['weatherDesc'][0]['value'],
                'visibility': current['visibility'],
                'forecast': []
            }
            for day in data.get('weather', [])[:3]:
                weather_data['forecast'].append({
                    'date': day['date'],
                    'max_c': day['maxtempC'],
                    'min_c': day['mintempC'],
                    'desc': day['hourly'][4]['weatherDesc'][0]['value'] if day['hourly'] else '',
                    'rain_mm': day.get('hourly', [{}])[0].get('precipMM', '0')
                })
    except Exception as e:
        error = f"Could not fetch weather data. Please check city name. ({str(e)})"
    return render_template('weather.html', weather=weather_data, error=error, city=city)
