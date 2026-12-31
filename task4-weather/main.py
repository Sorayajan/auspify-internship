import requests

city = input("Enter a city: ")
url = "https://geocoding-api.open-meteo.com/v1/search"
try:
    response = requests.get(url, params={"name": city, "count":1}, timeout=10)
    response.raise_for_status()
    data = response.json()
except requests.exceptions.RequestException:
    print("Could not get data check your internet and try again")
    raise SystemExit

place = data["results"][0]
latitude= place["latitude"]
longitude= place["longitude"]
print(place["name"], latitude, longitude)

weather_url = "https://api.open-meteo.com/v1/forecast"
weather_params= {
    "latitude" : latitude,
    "longitude" : longitude,
    "current" : "temperature_2m,weather_code"


}


try:

    weather_response = requests.get(weather_url, params=weather_params, timeout=10)
    weather_response.raise_for_status()
    weather = weather_response.json()
except requests.exceptions.RequestException:
    print("Could not get weather please try again")
    raise SystemExit

temperature = weather["current"]["temperature_2m"]
print("Temperature: ", temperature, "°C")

conditions ={
    0: "Clear",
    1: "Mostly Clear",
    2:"Partly Cloudy",
    3:"Cloudy",
    45: "Fog",
    61: "Light Rain",
    71: "Light Snow",
    95: "Thunderstorm"
}

code = weather["current"]["weather_code"]
print("Condition: ", conditions.get(code, "other"))