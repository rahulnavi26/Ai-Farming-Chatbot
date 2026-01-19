# chatbot.py
import requests

def get_weather_advice(city, crop):
    try:
        url = f"http://127.0.0.1:5000/weather?city={city}"
        response = requests.get(url)
        data = response.json()

        if 'error' in data:
            return f"Could not fetch weather data: {data['error']}"

        advice = (
            f"Weather in {data['city']}:\n"
            f"Temperature: {data['temperature']}°C\n"
            f"Humidity: {data['humidity']}%\n"
            f"Conditions: {data['conditions']}\n"
            f"Recommendation: {data['recommendation']}\n"
        )

        # Crop-specific advice
        if crop.lower() == "tomato":
            if data['temperature'] > 35:
                advice += "⚠️ Tomato plants may suffer from heat stress. Provide shade.\n"
            elif data['humidity'] < 40:
                advice += "💧 Consider extra irrigation.\n"
        elif crop.lower() == "wheat":
            if data['temperature'] > 32:
                advice += "⚠️ Wheat may need extra watering in this heat.\n"
        elif crop.lower() == "maize":
            if data['temperature'] > 34:
                advice += "⚠️ Maize plants may suffer from heat. Avoid irrigation during peak sun.\n"

        return advice

    except Exception as e:
        return f"Error fetching weather: {str(e)}"

def chatbot_response(crop, disease, city):
    # Step 1: Disease treatment (replace with your ML model output)
    disease_solution = f"Detected disease: {disease}. Suggested treatment: Use proper pesticide/fertilizer and follow care instructions."

    # Step 2: Weather advice
    weather_solution = get_weather_advice(city, crop)

    # Step 3: Combine
    return f"{disease_solution}\n\n{weather_solution}"

# --- Main flow ---
if __name__ == "__main__":
    print("Welcome to AI Farming Assistant!\n")

    crop = input("Enter your crop: ")
    
    # Simulate disease detection (replace with your model)
    disease = input("Detected disease (from uploaded photo): ")
    
    city = input("Enter your city or village: ")

    result = chatbot_response(crop, disease, city)
    print("\n" + result)
