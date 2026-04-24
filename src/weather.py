#!/usr/bin/env python3
"""
Weather App — main entry point.
Run from the project root: python src/weather.py
"""

import json
import os
import sys

from api     import get_current_weather, get_forecast
from display import (
    print_banner, print_current, print_forecast,
    print_history, print_error, print_info,
)

# History file lives next to .env at the project root
ROOT         = os.path.join(os.path.dirname(__file__), '..')
HISTORY_FILE = os.path.join(ROOT, '.search_history.json')
MAX_HISTORY  = 5


# ── History helpers ───────────────────────────────────────────────────────────

def load_history() -> list[str]:
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE) as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            pass
    return []


def save_history(history: list[str], city: str):
    # Remove duplicate then prepend, keep last MAX_HISTORY unique entries
    history = [c for c in history if c.lower() != city.lower()]
    history.insert(0, city)
    history = history[:MAX_HISTORY]
    try:
        with open(HISTORY_FILE, 'w') as f:
            json.dump(history, f)
    except OSError:
        pass
    return history


def load_last_city() -> str:
    history = load_history()
    return history[0] if history else ''


# ── Core search ───────────────────────────────────────────────────────────────

def search(city: str, history: list[str]) -> list[str]:
    try:
        current  = get_current_weather(city)
        forecast = get_forecast(city)
    except (LookupError, ValueError, ConnectionError, TimeoutError, RuntimeError) as e:
        print_error(str(e))
        return history

    # Use the official city name returned by the API
    official_name = current['name']
    history       = save_history(history, official_name)

    print_current(current)
    print_forecast(forecast)
    print_history(history)

    return history


# ── Interactive loop ──────────────────────────────────────────────────────────

def run():
    print_banner()

    history   = load_history()
    last_city = load_last_city()

    if last_city:
        print_info(f'\nLast searched city: {last_city}')

    while True:
        try:
            prompt = f'\nEnter city name (or "q" to quit)'
            if last_city:
                prompt += f' [Enter for {last_city}]'
            prompt += ': '

            city = input(prompt).strip()

            if city.lower() in ('q', 'quit', 'exit'):
                print_info('\nGoodbye! 👋\n')
                break

            if not city:
                if last_city:
                    city = last_city
                else:
                    print_error('Please enter a city name.')
                    continue

            history   = search(city, history)
            last_city = history[0] if history else last_city

        except KeyboardInterrupt:
            print_info('\n\nGoodbye! 👋\n')
            break
        except EOFError:
            # Non-interactive mode (e.g. piped input)
            break


# ── CLI: accept city as argument ──────────────────────────────────────────────

if __name__ == '__main__':
    if len(sys.argv) > 1:
        # python src/weather.py "Dhaka"
        print_banner()
        city    = ' '.join(sys.argv[1:])
        history = load_history()
        search(city, history)
    else:
        run()
