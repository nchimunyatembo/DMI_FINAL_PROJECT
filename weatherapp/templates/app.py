from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# Replace with your actual OpenWeatherMap API key
API_KEY = 'YOUR_API_KEY'
BASE_URL = 'http://api.openweathermap.org/data/2.5/weather?'

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        city = request.form.get('city')
        if not city:
            return render_template('home.html', error="Please enter a city name.")

        # Construct the API URL for the city
        url = f'{BASE_URL}q={city},ZM&appid={API_KEY}&units=metric'
        
        try:
            # Make the API request
            response = requests.get(url)
            response.raise_for_status() # Raise an exception for bad status codes
            
            data = response.json()
            
            # Check if the city was not found
            if data['cod'] == '404':
                return render_template('home.html', error="City not found.")
            
            # Extract relevant weather data
            weather_data = {
                'city': data['name'],
                'temperature': data['main']['temp'],
                'description': data['weather'][0]['description'].capitalize(),
                'icon': data['weather'][0]['icon'],
                'humidity': data['main']['humidity'],
                'wind_speed': data['wind']['speed']
            }
            return render_template('home.html', weather=weather_data)
            
        except requests.exceptions.RequestException as e:
            return render_template('home.html', error=f"Error fetching weather data: {e}")
            
    # Display the initial page
    return render_template('home.html')

if __name__ == '__main__':
    app.run(debug=True)