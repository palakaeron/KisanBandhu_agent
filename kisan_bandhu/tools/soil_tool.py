from langchain.tools import tool

@tool
def soil_tool(lat: float, lon: float) -> str:
    """Retrieves soil type, moisture %, and nutrient levels for given coordinates.
    Input: lat (float), lon (float)."""
    
    # MOCK DATA
    # TODO: Replace with ICAR-provided soil health card data or SoilGrids API
    
    # Mock for a saturated soil situation
    mock_data = {
        "soil_type": "Sandy Clay Loam",
        "moisture": "78%",
        "nutrients": {
            "N": "Low",
            "P": "Medium",
            "K": "High"
        },
        "ph": 6.2
    }
    
    return f"Soil report for ({lat}, {lon}): {mock_data}"
