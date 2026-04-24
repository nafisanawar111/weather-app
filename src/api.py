import requests
import os
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

API_KEY  = os.getenv('OPENWEATHER_API_KEY')
BASE_URL = 'https://api.openweathermap.org/data/2.5'


def _get(endpoint: str, params: dict) -> dict:
    """Make a GET request and return parsed JSON, or raise a descriptive error."""
    if not API_KEY or API_KEY == 'your_api_key_here':
        raise ValueError('API key not set. Add OPENWEATHER_API_KEY to your .env file.')

    params['appid'] = API_KEY
    params['units'] = 'metric'

    try:
        resp = requests.get(f'{BASE_URL}{endpoint}', params=params, timeout=8)
    except requests.exceptions.ConnectionError:
        raise ConnectionError('No internet connection. Please check your network.')
    except requests.exceptions.Timeout:
        raise TimeoutError('Request timed out. Try again in a moment.')

    if resp.status_code == 401:
        raise ValueError('Invalid API key. Check OPENWEATHER_API_KEY in your .env file.')
    if resp.status_code == 404:
        raise LookupError(f'City not found. Try a different spelling.')
    if not resp.ok:
        raise RuntimeError(f'API error {resp.status_code}: {resp.json().get("message", "Unknown error")}')

    return resp.json()


def get_current_weather(city: str) -> dict:
    return _get('/weather', {'q': city})


def get_forecast(city: str) -> dict:
    return _get('/forecast', {'q': city})
