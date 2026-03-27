from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AIMessage, BaseMessage
from kisan_bandhu.tools.weather_tool import weather_tool
from kisan_bandhu.tools.satellite_tool import satellite_tool
from kisan_bandhu.tools.soil_tool import soil_tool
from kisan_bandhu.tools.crop_knowledge import crop_knowledge_tool
from kisan_bandhu.tools.schemes_tool import government_schemes_tool
from kisan_bandhu.agent.prompts import SYSTEM_PROMPT
import kisan_bandhu.config as config
from typing import List, Optional, ClassVar

class MockChatModel(BaseChatModel):
    """Mock LLM for testing without API calls."""
    
    mock_responses: ClassVar[List[str]] = [
        "Based on the weather data, you should wait 2-3 days for the soil moisture to stabilize before sowing. The rainfall alert suggests delaying planting to avoid waterlogging of seeds.",
        "For Mandua cultivation in Almora district: Best planting season is June-July. Government schemes available: PM-KISAN (2000/acre/year), Pradhan Mantri Fasal Bima Yojana, State Agricultural Subsidy. Recommended practices: Use certified seeds, maintain spacing of 22.5 x 15 cm, avoid waterlogging.",
        "This appears to be late blight on potatoes. Immediate action: Remove affected leaves and stems, spray bordeaux mixture (1%) every 10 days, ensure proper ventilation. Resistant varieties: Kufri Chandramukhi, Kufri Badshah. Consult nearby ATMA center for guidance.",
        "The current weather is favorable. Monitor soil pH (6.0-7.5 optimal). Apply NPK fertilizer based on soil test results. Mulch the field to retain moisture. Irrigate if rainfall is less than 25mm per week.",
        "Recommended integrated pest management: Use neem oil spray, release beneficial insects, maintain field hygiene. For fungal issues use sulfur dust. Consult your local KVK for pest identification and treatment."
    ]
    call_count: int = 0
    
    def _generate(
        self,
        messages: List[BaseMessage],
        stop: Optional[List[str]] = None,
        **kwargs
    ):
        from langchain_core.outputs import ChatGeneration, ChatResult
        
        response_text = self.mock_responses[self.call_count % len(self.mock_responses)]
        self.call_count += 1
        return ChatResult(generations=[ChatGeneration(message=AIMessage(content=response_text))])
    
    def bind_tools(self, tools=None, **kwargs):
        """Mock implementation - just return self."""
        return self
    
    @property
    def _llm_type(self) -> str:
        return "mock"

class AgentExecutorCompat:
    """Compatibility wrapper for new LangChain 1.x agent API."""
    def __init__(self, agent_graph):
        self.agent_graph = agent_graph
    
    def invoke(self, input_dict):
        """Invoke agent with old API format: {"input": "..."}."""
        # Convert old format to new format
        user_input = input_dict.get("input", "")
        messages = [{"role": "user", "content": user_input}]
        
        # Invoke new agent with state graph
        result = self.agent_graph.invoke({"messages": messages})
        
        # Extract final response and convert back to old format
        messages = result.get("messages", [])
        if messages:
            final_message = messages[-1]
            output = final_message.content if hasattr(final_message, 'content') else str(final_message)
        else:
            output = str(result)
        
        return {"output": output}

def get_orchestrator_agent():
    # 1. Define tools
    tools = [
        weather_tool,
        satellite_tool,
        soil_tool,
        crop_knowledge_tool,
        government_schemes_tool
    ]
    
    # 2. Setup LLM (mock, groq, or openai)
    if config.MOCK_MODE:
        print("[MOCK MODE] Using simulated LLM - no API calls will be made")
        llm = MockChatModel()
    elif config.LLM_PROVIDER == "groq":
        print(f"[GROQ MODE] Using Groq API with model {config.GROQ_MODEL}")
        llm = ChatGroq(model=config.GROQ_MODEL, temperature=0, api_key=config.GROQ_API_KEY)
    else:
        print(f"[OPENAI MODE] Using OpenAI API with model {config.LLM_MODEL}")
        llm = ChatOpenAI(model=config.LLM_MODEL, temperature=0, api_key=config.OPENAI_API_KEY)
    
    # 3. Create agent using new LangChain 1.x API
    agent_graph = create_agent(
        model=llm,
        tools=tools,
        system_prompt=SYSTEM_PROMPT,
        debug=False
    )
    
    # 4. Return compatibility wrapper for old API
    return AgentExecutorCompat(agent_graph)
