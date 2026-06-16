import os
import requests
import re
from .error_handling import handle_api_error


def handle_api_intent(intent, user_input, entities=None):
    entities = entities or {}
    timeout = 10

    # Weather forecast support
    text_lower = user_input.lower()
    is_forecast = ("forecast" in text_lower) or re.search(r"\bfor\s+next\s+\d+\s+days?\b", text_lower)
    if intent == "weather" or is_forecast:
        api_key = os.getenv('WEATHER_API_KEY')
        if not api_key:
            return "Weather is available once you set WEATHER_API_KEY in your .env."
        city = entities.get("city") or "Delhi"
        days = 1
        if is_forecast:
            # Try to extract number of days from user_input
            m = re.search(r"(\d+)\s*(day|days)", text_lower)
            if m:
                days = min(int(m.group(1)), 7)  # WeatherAPI free tier supports up to 7 days
            else:
                days = 3  # Default to 3-day forecast
        if days == 1:
            url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}&aqi=no"
        else:
            url = f"http://api.weatherapi.com/v1/forecast.json?key={api_key}&q={city}&days={days}&aqi=no&alerts=no"
        try:
            resp = requests.get(url, timeout=timeout)
            if resp.status_code == 200:
                data = resp.json()
                location = data.get('location', {})
                city_name = location.get('name', city)
                country = location.get('country', '')
                if days == 1:
                    current = data.get('current', {})
                    temp_c = current.get('temp_c', 'n/a')
                    condition = current.get('condition', {}).get('text', 'n/a')
                    feels_like = current.get('feelslike_c', 'n/a')
                    humidity = current.get('humidity', 'n/a')
                    return f"🌤️ Weather in {city_name}, {country}:\n• Condition: {condition}\n• Temperature: {temp_c}°C (feels like {feels_like}°C)\n• Humidity: {humidity}%"
                else:
                    forecast_days = data.get('forecast', {}).get('forecastday', [])
                    lines = [f"🌤️ {days}-Day Forecast for {city_name}, {country}:"]
                    for day in forecast_days:
                        date = day.get('date', '')
                        day_info = day.get('day', {})
                        cond = day_info.get('condition', {}).get('text', 'n/a')
                        max_temp = day_info.get('maxtemp_c', 'n/a')
                        min_temp = day_info.get('mintemp_c', 'n/a')
                        lines.append(f"• {date}: {cond}, {min_temp}°C - {max_temp}°C")
                    return "\n".join(lines)
            elif resp.status_code == 401 or resp.status_code == 403:
                return "Weather API key seems invalid. Please check WEATHER_API_KEY."
            elif resp.status_code == 400:
                return f"I couldn't find weather info for '{city}'. Try another city."
            return "Sorry, couldn't get weather info."
        except Exception as e:
            return handle_api_error(e)

    elif intent == "news":
        api_key = os.getenv('NEWS_API_KEY')
        if not api_key:
            return "News is available once you set NEWS_API_KEY in your .env."
        topic = entities.get("topic") or "general"
        
        try:
            if topic == "general":
                # Get top headlines (works on free tier)
                url = f"https://newsapi.org/v2/top-headlines?apiKey={api_key}&language=en&pageSize=5"
            else:
                # Try category-based search first (free tier)
                # Map topics to categories
                category_map = {
                    "business": "business", "tech": "technology", "technology": "technology",
                    "sports": "sports", "cricket": "sports", "football": "sports",
                    "science": "science", "health": "health", "entertainment": "entertainment"
                }
                
                category = category_map.get(topic.lower())
                if category:
                    url = f"https://newsapi.org/v2/top-headlines?apiKey={api_key}&language=en&category={category}&pageSize=5"
                else:
                    # For country-specific or other topics, try with q parameter
                    url = f"https://newsapi.org/v2/top-headlines?apiKey={api_key}&language=en&q={topic}&pageSize=5"
            
            resp = requests.get(url, timeout=timeout)
            if resp.status_code == 200:
                data = resp.json()
                articles = data.get('articles', [])
                if not articles:
                    return f"No recent news found for '{topic}'. Try: business, technology, sports, science, health, or entertainment."
                headlines = "\n".join([f"• {a.get('title', 'Untitled')}" for a in articles[:3]])
                if topic == "general":
                    return f"📰 Top Headlines:\n{headlines}"
                else:
                    return f"📰 Latest news on '{topic}':\n{headlines}"
            elif resp.status_code == 401:
                return "News API key seems invalid. Please check NEWS_API_KEY."
            elif resp.status_code == 426:
                return "Your News API plan doesn't support this query. Try 'tell me news' for top headlines."
            return "Sorry, couldn't get news info."
        except Exception as e:
            return handle_api_error(e)

    return "API intent not handled."
