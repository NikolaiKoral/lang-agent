#!/usr/bin/env python3
"""
Test a single agent with real API call
"""

import os
import sys
sys.path.insert(0, os.path.dirname(__file__))

from langroid import ChatAgent, ChatAgentConfig, Task
from langroid.language_models.openai_gpt import OpenAIGPTConfig

def test_single_agent():
    """Test a single agent with real OpenAI API call"""
    
    print("=" * 80)
    print("🔬 TESTING SINGLE AGENT WITH REAL API")
    print("=" * 80)
    
    # Configure agent with GPT-3.5 for cost efficiency
    config = ChatAgentConfig(
        name="Test_Agent",
        llm=OpenAIGPTConfig(
            chat_model="gpt-3.5-turbo",
            temperature=0.1,
        ),
        system_message="""You are a business analyst. Analyze the following case concisely."""
    )
    
    # Create agent
    agent = ChatAgent(config)
    
    # Create task
    task = Task(agent, interactive=False)
    
    # Test query
    query = """
    Quick analysis: Should we implement a 25 kr fee on Click & Collect orders under 150 kr?
    Data: Annual loss from small orders is 314k kr. Alternative is 100 kr customer acquisition cost for stores.
    Give a one-line recommendation.
    """
    
    print("\n📝 Query:", query.strip())
    print("\n🤖 Making API call to GPT-3.5-turbo...")
    
    try:
        # Run the task
        result = task.run(query)
        
        print("\n✅ Response:")
        print("-" * 40)
        if result and result.content:
            print(result.content)
        else:
            print("No response received")
            
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        
    print("\n" + "=" * 80)

if __name__ == "__main__":
    # Check API key
    if not os.environ.get("OPENAI_API_KEY"):
        print("❌ OPENAI_API_KEY not set")
        sys.exit(1)
    
    print("✅ OpenAI API key found")
    test_single_agent()