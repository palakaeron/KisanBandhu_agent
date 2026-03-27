from langchain.tools import tool

@tool
def satellite_tool(lat: float, lon: float) -> str:
    """Retrieves satellite-derived NDVI score and crop stress level for given coordinates.
    Input: lat (float), lon (float)."""
    
    # MOCK DATA
    # TODO: Replace with Sentinel-2 / Landsat data via Planet or Sentinel Hub API
    
    # Mock for moderate stress situation
    mock_data = {
        "ndvi_score": 0.42,
        "crop_stress": "MILD STRESS DETECTED",
        "description": "Lower NDVI than seasonal average. Likely moisture or nutrient deficit."
    }
    
    return f"Satellite analysis for ({lat}, {lon}): {mock_data}"
