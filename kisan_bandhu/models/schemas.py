from pydantic import BaseModel
from typing import Optional

class AdvisoryRequest(BaseModel):
    query: str
    lat: Optional[float] = 30.3165 # Default Dehradun
    lon: Optional[float] = 78.0322
    district: Optional[str] = "Dehradun"

class AdvisoryResponse(BaseModel):
    advisory: str
    status: str = "success"

class HealthCheckResponse(BaseModel):
    status: str = "healthy"
    version: str = "1.0.0"
