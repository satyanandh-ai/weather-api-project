# Weather API Project

A FastAPI project that fetches real-time weather data using the OpenWeather API.

## Features

- FastAPI
- OpenWeather API Integration
- Environment Variables (.env)
- Error Handling
- Dynamic City Search

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
uvicorn weather_api:app --reload
```

## Example Request

```http
GET /weather?city=hyderabad
```

## Technologies Used

- Python
- FastAPI
- Requests
- OpenWeather API