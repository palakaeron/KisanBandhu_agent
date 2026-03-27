from langchain.tools import tool

@tool
def government_schemes_tool(state: str, crop: str) -> str:
    """Finds eligible government schemes and subsidies based on state and crop.
    Input: state (str), crop (str)."""
    
    # MOCK DATA
    # TODO: Replace with DB query or DBT/PM-KISAN API integration
    
    # Mock for a millet mission and PM-KISAN scenario in Uttarakhand
    mock_data = [
        {
            "name": "PM-KISAN",
            "benefit": "Rs. 6,000/year in 3 installments",
            "status": "Ongoing registration",
            "info": "Register at nearest CSC with Aadhaar."
        },
        {
            "name": "Uttarakhand State Millet Mission",
            "benefit": "Subsidized seeds for Mandua & Jhingora + Buyback guarantee",
            "info": "Contact District Agriculture Office for seed allocation."
        }
    ]
    
    return f"Schemes for {crop} in {state}: {mock_data}"
