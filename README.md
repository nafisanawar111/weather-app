# 🌤️ Python Weather App

A beautiful terminal-based weather app that fetches real-time weather data
for any city in the world using the OpenWeatherMap API.

---

## Features

- Current weather: temperature, feels like, humidity, wind, visibility, sunrise/sunset
- 5-day forecast with weather icons
- Search history (last 5 cities remembered)
- Colored terminal output
- Graceful error handling (city not found, no internet, invalid key)

---

## Get a Free API Key

1. Go to [openweathermap.org](https://openweathermap.org)
2. Click **Sign Up** and create a free account
3. Go to **API Keys** in your account dashboard
4. Copy your default key (or generate a new one)
5. The free tier includes current weather + 5-day forecast — no credit card needed

---

## Installation

```bash
# 1. Clone the repo
git clone https://github.com/nafisanawar111/weather-app.git
cd weather-app

# 2. Install dependencies
pip install -r requirements.txt

# 3. Add your API key
# Edit .env and replace the placeholder:
#   OPENWEATHER_API_KEY=your_api_key_here
```

---

## How to Run

```bash
# Interactive mode (prompts for city)
python src/weather.py

# Direct mode (pass city as argument)
python src/weather.py Dhaka
python src/weather.py "New York"
python src/weather.py London
```

---

## Sample Output

```
╔══════════════════════════════════════╗
║     🌤️  WEATHER APP by Sumaiya      ║
╚══════════════════════════════════════╝

📍 City:          Dhaka, BD
📅 Date:          Friday, April 24, 2026
⏰ Time:          2:30 PM

🌡️  Temperature:   32°C / 89.6°F
🤔 Feels Like:    35°C
⛅ Condition:     Partly Cloudy
💧 Humidity:      78%
💨 Wind Speed:    12 km/h
👁️  Visibility:    8.0 km
🌅 Sunrise:       5:48 AM
🌇 Sunset:        6:32 PM

📆 5-DAY FORECAST:
  Sat → ⛅ 30°C / Partly Cloudy
  Sun → 🌧️  27°C / Light Rain
  Mon → ☀️  33°C / Clear Sky
  Tue → 🌤️  31°C / Few Clouds
  Wed → ⛈️  25°C / Thunderstorm

🔍 Recent Searches: Dhaka, London, Tokyo
```

---

## Project Structure

```
weather-app/
├── src/
│   ├── weather.py      ← main app & interactive loop
│   ├── api.py          ← OpenWeatherMap API calls
│   └── display.py      ← terminal formatting & colors
├── .env                ← your API key (gitignored)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Author

**Sumaiya Nafisa Nawar**
GitHub: [github.com/nafisanawar111](https://github.com/nafisanawar111)
