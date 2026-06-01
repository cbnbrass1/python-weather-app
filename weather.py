import requests

API_KEY = "YOUR_API_KEY"
CITY = input("Enter city name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

try:
    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:
        city = data["name"]
        country = data["sys"]["country"]
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"]
        wind_speed = data["wind"]["speed"]

        print("\n=== Weather Report ===")
        print(f"Location: {city}, {country}")
        print(f"Temperature: {temperature}°C")
        print(f"Humidity: {humidity}%")
        print(f"Condition: {description.title()}")
        print(f"Wind Speed: {wind_speed} m/s")

    else:
        print("City not found or API error.")

except requests.exceptions.RequestException as e:
    print("Error:", e)
