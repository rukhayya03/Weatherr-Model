import requests

# Replace with your own API key from OpenWeatherMap
API_KEY = "6bca372836a9c2c24b1fbac61370aeb6"

# Ask user for city
city = input("Enter city name: ").strip()  # remove leading/trailing spaces

# API URL
url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

try:
    # Send request
    response = requests.get(url)
    data = response.json()

    # Check if city is found
    if data.get("cod") != 200:
        message = data.get("message", "Unknown error occurred")
        print(f"City not found! ({message})")
    else:
        temp = data["main"]["temp"]
        weather = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]
        print(f"Weather in {city}:")
        print(f"Temperature: {temp}°C")
        print(f"Condition: {weather}")
        print(f"Humidity: {humidity}%")

except requests.exceptions.RequestException as e:
    print("Error connecting to the API:", e)
