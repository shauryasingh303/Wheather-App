import requests
import os
from dotenv import load_dotenv
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
def get_weather(city):
    if not API_KEY:
        print("API key not found!")
        return
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }
    try:
        response = requests.get(
            BASE_URL,
            params=params,
            timeout=10
        )
        response.raise_for_status()
        data = response.json()
        city_name = data["name"]
        country = data["sys"]["country"]
        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        weather = data["weather"][0]["description"]
        print("\n========== WEATHER REPORT ==========")
        print("City:", city_name)
        print("Country:", country)
        print("Temperature:", temperature, "°C")
        print("Feels Like:", feels_like, "°C")
        print("Humidity:", humidity, "%")
        print("Pressure:", pressure, "hPa")
        print("Weather:", weather)
        print("====================================")
    except requests.exceptions.HTTPError:
        if response.status_code == 404:
            print("City not found!")
        elif response.status_code == 401:
            print("Invalid API key or API access not active.")
        else:
            print("Weather API error:", response.status_code)
    except requests.exceptions.RequestException as error:
        print("Network error:", error)
    except (KeyError, IndexError, ValueError):
        print("Unable to read weather data.")
def main():
    print("====================================")
    print("       LIVE WEATHER APPLICATION")
    print("====================================")
    while True:
        city = input("\nEnter city name (or exit): ").strip()
        if city.lower() == "exit":
            print("Thank you for using Weather App!")
            break
        if not city:
            print("Please enter a city name.")
            continue
        get_weather(city)
if __name__ == "__main__":
    main()