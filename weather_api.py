from fastapi import FastAPI, HTTPException
from dotenv import load_dotenv
import os
import requests

# Load environment variables
load_dotenv()

API_KEY = os.getenv("API_KEY")

if not API_KEY:
    raise ValueError("API_KEY not found in .env file")


app = FastAPI(
    title="Weather API Project",
    description="A FastAPI project that fetches weather data from OpenWeather API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Weather API Project",
        "docs": "/docs"
    }


@app.get("/about")
def about():
    return {
        "project": "Weather API",
        "purpose": "Learning FastAPI and External APIs",
        "developer": "Satya"
    }


@app.get("/weather")
def get_weather(city: str):
    """
    Get current weather information for a city.
    Example:
    /weather?city=hyderabad
    """

    url = (
        "https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={API_KEY}&units=metric"
    )

    response = requests.get(url)

    if response.status_code != 200:
        raise HTTPException(
            status_code=404,
            detail="City not found"
        )

    weather_data = response.json()

    return {
        "city": weather_data["name"],
        "country": weather_data["sys"]["country"],
        "temperature_celsius": weather_data["main"]["temp"],
        "feels_like": weather_data["main"]["feels_like"],
        "humidity": weather_data["main"]["humidity"],
        "condition": weather_data["weather"][0]["main"],
        "wind_speed": weather_data["wind"]["speed"]
    }


@app.get("/github-user")
def get_github_user(username: str):
    return {
        "message": f"GitHub username received: {username}"
    }