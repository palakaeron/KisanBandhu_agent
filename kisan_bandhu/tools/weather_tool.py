from langchain.tools import tool
from typing import Optional

@tool
def weather_tool(lat: float, lon: float, days: int = 3) -> str:
    """Provides hyper-local weather forecast (rainfall, temp, humidity, alerts) for given coordinates.
    Input: lat (float), lon (float), days (int)."""
    
    # MOCK DATA
    # TODO: Replace with real OpenWeatherMap or Tomorrow.io API
    
    # Simulate a high rainfall alert scenario for Uttarakhand
    mock_data = {
        "rainfall": "85mm (next 48h)",
        "temp": "12°C - 24°C",
        "humidity": "88%",
        "alerts": "HIGH RAINFALL ALERT: Potential landslide risk in hills."
    }
    
    return f"Weather for ({lat}, {lon}) over next {days} days: {mock_data}"
