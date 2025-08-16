import requests
from django.shortcuts import render 
import json
import urllib.request
from django.conf import settings


# Replace with your actual OpenWeatherMap API key
API_KEY = '5c58156ef7672fa2a58106134e5b9256'
BASE_URL = 'http://api.openweathermap.org/data/2.5/weather?'

API_KEY = settings.OPENWEATHER_API_KEY

def home(request):
    weather_data = None
    error = None
    if request.method == 'POST':
        city = request.POST.get('city')
        if not city:
            error = "Please enter a city name."
        else:
            url = f'{BASE_URL}q={city},ZM&appid={API_KEY}&units=metric'
            try:
                response = requests.get(url)
                response.raise_for_status()
                data = response.json()
                if data.get('cod') == '404':
                    error = "City not found."
                else:
                    weather_data = {
                        'city': data['name'],
                        'temperature': data['main']['temp'],
                        'description': data['weather'][0]['description'].capitalize(),
                        'icon': data['weather'][0]['icon'],
                        'humidity': data['main']['humidity'],
                        'wind_speed': data['wind']['speed']
                    }
            except requests.exceptions.RequestException as e:
                error = f"Error fetching weather data: {e}"
    return render(request, 'home.html', {'weather': weather_data, 'error': error})


   
# Create your views here.


def weather(request):

    if request.method == 'POST':
        city = request.POST['city']

        source = urllib.request.urlopen('http://api.openweathermap.org/data/2.5/weather?q=' + city + '&appid=5c58156ef7672fa2a58106134e5b9256').read()
        list_of_data = json.loads(source)

        data = {
            "country_code": str(list_of_data['sys']['country']),
            "coordinate": str(list_of_data['coord']['lon']) + ', '
            + str(list_of_data['coord']['lat']),

            "temp": str(list_of_data['main']['temp']) + ' °C',
            "pressure": str(list_of_data['main']['pressure']),
            "humidity": str(list_of_data['main']['humidity']),
            'main': str(list_of_data['weather'][0]['main']),
            'description': str(list_of_data['weather'][0]['description']),
            'icon': list_of_data['weather'][0]['icon'],
        }
        print(data)
    else:
        data = {}

    return render(request, "app.html", data)
    
def forecast(request):
    # Placeholder for forecast view logic
    return render(request, 'weather.html')