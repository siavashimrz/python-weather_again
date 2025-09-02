import requests
from pprint import pprint
from dotenv import load_dotenv
import os

load_dotenv()

def get_weather(city = 'Amol'):
    weather_data = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={os.getenv('API_KEY')}&units=metric").json()

    return weather_data

if __name__ == '__main__':
    print('***  Get Weather Conditions  ***')
    city = input("Enter city name:\n>>>  ")

    if not bool(city.split()):
        city = 'Amol'
        
    weather_data = get_weather(city)
    pprint(weather_data)


