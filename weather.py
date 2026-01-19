# weather_api.py
from flask import Flask, jsonify, request
import requests

app = Flask(__name__)

API_KEY = "ff6a22437eb41c9489793851bdeb2246"  # Replace with your OpenWeatherMap API key

@app.route('/weather', methods=['GET'])
def get_weather():
    try:
        city = request.args.get('city', None)
        if not city:
            return jsonify({'error': 'City parameter is required'}), 400

        # Call OpenWeatherMap API
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()

        if response.status_code != 200 or 'main' not in data:
            return jsonify({'error': 'Failed to fetch weather data', 'details': data}), 400

        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        conditions = data['weather'][0]['description'].title()

        # Recommendation based on temperature
        if temperature < 30:
            recommendation = "🌤️ Good conditions for most crops."
        elif temperature < 35:
            recommendation = "🌞 Warm weather — maintain evening irrigation schedule."
        else:
            recommendation = "🔥 Very hot! Avoid irrigation in peak heat."

        return jsonify({
            'city': city,
            'temperature': temperature,
            'humidity': humidity,
            'conditions': conditions,
            'recommendation': recommendation
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
