import requests
from typing import Tuple, List, Optional
from datetime import datetime, timezone

USER_AGENT = "MultiAgentTourism/2.0 (email@example.com)"

def get_coordinates(place: str) -> Optional[Tuple[float, float, str]]:
    url = "https://nominatim.openstreetmap.org/search"
    params = {'q': place, 'format': 'json', 'limit': 1, 'addressdetails': 1}
    headers = {'User-Agent': USER_AGENT}
    try:
        resp = requests.get(url, params=params, headers=headers, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        if not data:
            return None
        item = data[0]
        return (float(item['lat']), float(item['lon']), item.get('display_name',''))
    except Exception as e:
        return None

def get_weather(lat: float, lon: float) -> Optional[str]:
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        'latitude': lat,
        'longitude': lon,
        'hourly': 'temperature_2m,precipitation_probability',
        'current_weather': True,
        'timezone': 'auto'
    }
    try:
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        # current temperature
        current = data.get('current_weather') or {}
        temp = current.get('temperature')
        # attempt to find nearest hourly precipitation_probability matching current hour
        precip = None
        try:
            hourly = data.get('hourly', {})
            times = hourly.get('time', [])
            probs = hourly.get('precipitation_probability', [])
            if times and probs and temp is not None:
                # find index nearest to current UTC hour by matching time strings
                now_iso = datetime.now(timezone.utc).astimezone().replace(minute=0, second=0, microsecond=0).isoformat()
                # find exact or fallback to first element
                if now_iso in times:
                    idx = times.index(now_iso)
                else:
                    idx = 0
                precip = probs[idx] if idx < len(probs) else None
        except Exception:
            precip = None
        if temp is None:
            return None
        if precip is None:
            return f"It's currently {temp}°C (precipitation probability not available)."
        return f"It's currently {temp}°C with a {precip}% chance of precipitation."
    except Exception as e:
        return None

def get_places(lat: float, lon: float, radius_m: int = 5000, max_results: int = 5) -> Optional[List[str]]:
    url = "https://overpass-api.de/api/interpreter"
    # Overpass QL - search nodes/ways/rels with tourism/historic/leisure/amenity tags
    query = f"""[out:json][timeout:25];
(
  node(around:{radius_m},{lat},{lon})[tourism~"attraction|zoo|viewpoint|theme_park"];
  node(around:{radius_m},{lat},{lon})[historic];
  node(around:{radius_m},{lat},{lon})[leisure=park];
  node(around:{radius_m},{lat},{lon})[amenity=museum];
  way(around:{radius_m},{lat},{lon})[tourism~"attraction|zoo|viewpoint|theme_park"];
  way(around:{radius_m},{lat},{lon})[historic];
  way(around:{radius_m},{lat},{lon})[leisure=park];
  way(around:{radius_m},{lat},{lon})[amenity=museum];
  relation(around:{radius_m},{lat},{lon})[tourism];
  relation(around:{radius_m},{lat},{lon})[historic];
);
out center;"""
    headers = {'User-Agent': USER_AGENT, 'Content-Type': 'text/plain'}
    try:
        resp = requests.post(url, data=query.encode('utf-8'), headers=headers, timeout=20)
        resp.raise_for_status()
        data = resp.json()
        elements = data.get('elements', [])
        names = []
        seen = set()
        for el in elements:
            tags = el.get('tags', {})
            name = tags.get('name')
            if not name:
                # try alternate descriptors
                name = tags.get('operator') or tags.get('wikidata')
            if name and name not in seen:
                seen.add(name)
                names.append(name)
            if len(names) >= max_results:
                break
        if not names:
            return None
        return names
    except Exception as e:
        return None

class WeatherAgent:
    def fetch(self, place: str):
        coords = get_coordinates(place)
        if not coords:
            return None
        lat, lon, display = coords
        return get_weather(lat, lon)

class PlacesAgent:
    def fetch(self, place: str):
        coords = get_coordinates(place)
        if not coords:
            return None
        lat, lon, display = coords
        return get_places(lat, lon)

class TourismAgent:
    def __init__(self):
        self.weather = WeatherAgent()
        self.places = PlacesAgent()

    def handle(self, user_text: str, place: str, intents: set):
        # verify coordinates first
        coords = get_coordinates(place)
        if not coords:
            return "I don't think this place exists. Please try another location."
        _, _, display = coords
        parts = []
        if 'weather' in intents:
            w = self.weather.fetch(place)
            parts.append(w or "Weather information is not available right now.")
        if 'places' in intents:
            p = self.places.fetch(place)
            if p:
                bulleted = "\n" + "\n".join(f"- {x}" for x in p)
                parts.append(f"In {place} these are the places you can visit:{bulleted}")
            else:
                parts.append("Places information is not available right now.")
        return "\n\n".join(parts)
