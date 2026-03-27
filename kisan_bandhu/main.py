from fastapi import FastAPI, HTTPException
from kisan_bandhu.models.schemas import AdvisoryRequest, AdvisoryResponse, HealthCheckResponse
from kisan_bandhu.agent.orchestrator import get_orchestrator_agent
import uvicorn

app = FastAPI(
    title="Kisan Bandhu AI",
    description="Climate intelligence for Uttarakhand farmers",
    version="1.0.0"
)

# Initialize agent executor
agent_executor = get_orchestrator_agent()

@app.get("/health", response_model=HealthCheckResponse)
async def health_check():
    return HealthCheckResponse()

@app.post("/advisory", response_model=AdvisoryResponse)
async def get_advisory(request: AdvisoryRequest):
    try:
        # Construct full input for the agent
        full_input = f"Location: {request.district} (Lat: {request.lat}, Lon: {request.lon}). Farmer query: {request.query}"
        
        # Invoke agent
        response = agent_executor.invoke({"input": full_input})
        
        return AdvisoryResponse(advisory=response["output"])
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
