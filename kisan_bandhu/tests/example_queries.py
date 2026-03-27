import sys
from kisan_bandhu.agent.orchestrator import get_orchestrator_agent
import os

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

# Initialize agent
agent_executor = get_orchestrator_agent()

queries = [
    {
        "district": "Dehradun",
        "lat": 30.3165,
        "lon": 78.0322,
        "query": "I am a wheat farmer in Dehradun. It has been raining a lot. Should I sow my wheat now?"
    },
    {
        "district": "Almora",
        "lat": 29.5892,
        "lon": 79.6467,
        "query": "I'm in Almora, I want to grow Mandua. What are the schemes available and what's the best practice?"
    },
    {
        "district": "Chamoli",
        "lat": 30.4150,
        "lon": 79.3241,
        "query": "My potato leaves are turning brown and black in Chamoli. What should I do?"
    }
]

def run_examples():
    for i, q in enumerate(queries):
        print(f"\n--- EXAMPLE {i+1} ---")
        print(f"Query: {q['query']}")
        full_input = f"Location: {q['district']} (Lat: {q['lat']}, Lon: {q['lon']}). Farmer query: {q['query']}"
        response = agent_executor.invoke({"input": full_input})
        print("\nAGENT OUTPUT:")
        print(response["output"])
        print("-" * 30)

if __name__ == "__main__":
    run_examples()
