#!/usr/bin/env python3
"""
Simple API test with explicit parameters
"""

import os
import sys
sys.path.insert(0, os.path.dirname(__file__))

import langroid as lr
from langroid.language_models.openai_gpt import OpenAIGPTConfig

def test_api():
    """Test OpenAI API with simple configuration"""
    
    print("🔬 SIMPLE API TEST")
    print("=" * 40)
    
    # Create LLM config with explicit max_tokens
    llm_config = OpenAIGPTConfig(
        chat_model="gpt-3.5-turbo",
        temperature=0.1,
        max_tokens=500,  # Explicit limit
        timeout=30,
    )
    
    # Create agent
    agent_config = lr.ChatAgentConfig(
        name="CC_Analyst",
        llm=llm_config,
        system_message="You are a concise business analyst."
    )
    
    agent = lr.ChatAgent(agent_config)
    
    # Simple question
    question = "Should we charge 25 kr fee on small orders if we lose 314k annually? Answer in one sentence."
    
    print(f"Question: {question}")
    print("\nCalling API...")
    
    try:
        # Use agent's llm directly
        response = agent.llm.chat(question, max_tokens=100)
        
        print(f"\n✅ Response: {response.content}")
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
    
    print("=" * 40)

if __name__ == "__main__":
    if not os.environ.get("OPENAI_API_KEY"):
        print("❌ No OpenAI API key")
        sys.exit(1)
    
    test_api()