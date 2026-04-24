from datetime import datetime, timezone, timedelta
from colorama import Fore, Style, init

init(autoreset=True)

# ── Emoji maps ────────────────────────────────────────────────────────────────

WEATHER_ICONS = {
    'Clear':        '☀️ ',
    'Clouds':       '⛅',
    'Rain':         '🌧️ ',
    'Drizzle':      '🌦️ ',
    'Thunderstorm': '⛈️ ',
    'Snow':         '❄️ ',
    'Mist':         '🌫️ ',
    'Smoke':        '🌫️ ',
    'Haze':         '🌫️ ',
    'Dust':         '🌫️ ',
    'Fog':          '🌫️ ',
    'Sand':         '🌫️ ',
    'Ash':          '🌫️ ',
    'Squall':       '💨',
    'Tornado':      '🌪️ ',
}

DAY_ABBR = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']


def _icon(condition: str) -> str:
    return WEATHER_ICONS.get(condition, '🌡️ ')


def _c_to_f(c: float) -> float:
    return round(c * 9 / 5 + 32, 1)


def _utc_to_local(timestamp: int, offset_sec: int) -> datetime:
    tz  = timezone(timedelta(seconds=offset_sec))
    return datetime.fromtimestamp(timestamp, tz=tz)


def _fmt_time(dt: datetime) -> str:
    return dt.strftime('%I:%M %p').lstrip('0')


def _section(title: str) -> str:
    return f'\n{Fore.CYAN}{Style.BRIGHT}{title}{Style.RESET_ALL}'


# ── Banner ────────────────────────────────────────────────────────────────────

def print_banner():
    banner = (
        f'\n{Fore.MAGENTA}{Style.BRIGHT}'
        '╔══════════════════════════════════════╗\n'
        '║     🌤️  WEATHER APP by Sumaiya      ║\n'
        '╚══════════════════════════════════════╝'
        f'{Style.RESET_ALL}'
    )
    print(banner)


# ── Current weather ───────────────────────────────────────────────────────────

def print_current(data: dict):
    offset  = data['timezone']
    now     = _utc_to_local(data['dt'], offset)
    sunrise = _utc_to_local(data['sys']['sunrise'], offset)
    sunset  = _utc_to_local(data['sys']['sunset'],  offset)

    city      = data['name']
    country   = data['sys']['country']
    condition = data['weather'][0]['main']
    desc      = data['weather'][0]['description'].title()
    temp_c    = round(data['main']['temp'])
    feels_c   = round(data['main']['feels_like'])
    humidity  = data['main']['humidity']
    wind_kmh  = round(data['wind']['speed'] * 3.6)
    vis_km    = round(data.get('visibility', 0) / 1000, 1)

    W  = Fore.WHITE  + Style.BRIGHT
    Y  = Fore.YELLOW + Style.BRIGHT
    G  = Fore.GREEN  + Style.BRIGHT
    R  = Style.RESET_ALL

    print(f'\n{W}📍 City:          {Y}{city}, {country}{R}')
    print(f'{W}📅 Date:          {Y}{now.strftime("%A, %B %d, %Y")}{R}')
    print(f'{W}⏰ Time:          {Y}{_fmt_time(now)}{R}')

    print(f'\n{W}🌡️  Temperature:   {Y}{temp_c}°C / {_c_to_f(temp_c)}°F{R}')
    print(f'{W}🤔 Feels Like:    {Y}{feels_c}°C{R}')
    print(f'{W}{_icon(condition)} Condition:     {G}{desc}{R}')
    print(f'{W}💧 Humidity:      {Y}{humidity}%{R}')
    print(f'{W}💨 Wind Speed:    {Y}{wind_kmh} km/h{R}')
    print(f'{W}👁️  Visibility:    {Y}{vis_km} km{R}')
    print(f'{W}🌅 Sunrise:       {Y}{_fmt_time(sunrise)}{R}')
    print(f'{W}🌇 Sunset:        {Y}{_fmt_time(sunset)}{R}')


# ── 5-day forecast ────────────────────────────────────────────────────────────

def print_forecast(data: dict):
    offset = data['city']['timezone']

    # Pick one reading per day (prefer midday); skip today
    days: dict[str, dict] = {}
    today = _utc_to_local(data['list'][0]['dt'], offset).date()

    for entry in data['list']:
        dt   = _utc_to_local(entry['dt'], offset)
        date = dt.date()
        if date == today:
            continue
        key = date.isoformat()
        # Prefer the 12:00 slot; otherwise take the first available
        if key not in days or dt.hour == 12:
            days[key] = entry

    W = Fore.WHITE  + Style.BRIGHT
    Y = Fore.YELLOW + Style.BRIGHT
    R = Style.RESET_ALL

    print(f'\n{Fore.CYAN}{Style.BRIGHT}📆 5-DAY FORECAST:{R}')
    for key, entry in list(days.items())[:5]:
        date      = datetime.fromisoformat(key)
        day_name  = DAY_ABBR[date.weekday()]
        condition = entry['weather'][0]['main']
        desc      = entry['weather'][0]['description'].title()
        temp      = round(entry['main']['temp'])
        icon      = _icon(condition)
        print(f'  {W}{day_name}{R} → {icon} {Y}{temp}°C{R} / {desc}')


# ── Search history ────────────────────────────────────────────────────────────

def print_history(history: list[str]):
    if not history:
        return
    W = Fore.WHITE + Style.BRIGHT
    C = Fore.CYAN  + Style.BRIGHT
    R = Style.RESET_ALL
    cities = ', '.join(history)
    print(f'\n{W}🔍 Recent Searches: {C}{cities}{R}\n')


# ── Error messages ────────────────────────────────────────────────────────────

def print_error(msg: str):
    print(f'\n{Fore.RED}{Style.BRIGHT}❌  {msg}{Style.RESET_ALL}\n')


def print_info(msg: str):
    print(f'{Fore.CYAN}{msg}{Style.RESET_ALL}')
