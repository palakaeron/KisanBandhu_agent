#!/usr/bin/env python3
"""Quick test of the agent"""

import sys
sys.path.insert(0, 'c:\\agent007')

from kisan_bandhu.agent.orchestrator import get_orchestrator_agent

print("Testing Kisan Bandhu Agent with Groq...")
agent = get_orchestrator_agent()

# Test query
test_input = "Location: Dehradun (Lat: 30.3165, Lon: 78.0322). Farmer query: Should I sow wheat now?"
print(f"Query: {test_input}")

result = agent.invoke({"input": test_input})
print(f"\nResponse: {result['output'][:200]}...")
print("SUCCESS: Agent is working!")