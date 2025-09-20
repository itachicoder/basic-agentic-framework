import requests

def get_weather(location):
    """
    Get weather information for a location
    In a real app, you'd use a weather API like OpenWeatherMap
    """
    # Mock response for now - replace with real API
    mock_data = {
        "new york": "72°F, Sunny ☀️",
        "london": "65°F, Cloudy ☁️", 
        "tokyo": "78°F, Rainy 🌧️",
        "paris": "70°F, Partly Cloudy ⛅"
    }
    
    location_lower = location.lower()
    if location_lower in mock_data:
        return f"Weather in {location}: {mock_data[location_lower]}"
    else:
        return f"Weather in {location}: 75°F, Clear skies (Mock data)"

# Function definition for OpenAI
WEATHER_FUNCTION = {
    "name": "get_weather",
    "description": "Get current weather information for any city or location",
    "parameters": {
        "type": "object",
        "properties": {
            "location": {
                "type": "string",
                "description": "The city or location to get weather for"
            }
        },
        "required": ["location"]
    }
}