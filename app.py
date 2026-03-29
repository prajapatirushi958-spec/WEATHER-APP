from flask import Flask, render_template, request
import requests

# Create the Flask app
app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def my_weather_app():
    weather_info = None
    city_name = ""
    # This variable will decide the 'Vibe' of the UI
    weather_vibe = "normal" 

    if request.method == 'POST':
        city_name = request.form.get('city')
        # My API Key
        my_key = "db185967493497e4efcf5fbdad79bd83" 
        
        # URL to get weather from OpenWeather
        api_url = f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={my_key}&units=metric"
        
        # Fetching data
        response = requests.get(api_url)
        data = response.json()

        if response.status_code == 200:
            weather_info = data
            current_temp = data['main']['temp']
            
            # --- MAGIC TOUCH LOGIC (VIBE UPDATER) ---
            if current_temp < 15:
                weather_vibe = "cold"   # Blue Vibe
            elif 15 <= current_temp <= 30:
                weather_vibe = "normal" # Green Vibe
            else:
                weather_vibe = "hot"    # Orange/Red Vibe
        else:
            weather_info = {"error": "City not found!"}

    return render_template('index.html', weather=weather_info, city=city_name, vibe=weather_vibe)

if __name__ == '__main__':
    app.run(debug=True)    