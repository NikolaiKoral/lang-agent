#!/usr/bin/env python3
"""
Test Business Analyst with LIVE API calls
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

sys.path.insert(0, os.path.dirname(__file__))

import langroid as lr
from langroid.language_models.openai_gpt import OpenAIGPTConfig

def test_business_analyst_live():
    """Test the Business Analyst with real API calls"""
    
    print("=" * 80)
    print("🚀 BUSINESS ANALYST - LIVE API TEST")
    print("=" * 80)
    
    # Click & Collect data
    cc_analysis = """
    Analyze this business case:
    - We lose 314,000 kr annually on small Click & Collect orders
    - Average loss per small order: 37.52 kr
    - Proposed solution: 25 kr fee on orders under 150 kr
    - Alternative: Drive customers to stores (CAC: 100 kr per visit)
    - 73% of competitors have similar fees
    
    Should we implement the fee? Give a brief recommendation with key numbers.
    """
    
    print("\n📊 Creating Business Analyst Agent...")
    
    # Configure with GPT-3.5 for cost efficiency
    agent_config = lr.ChatAgentConfig(
        name="Business_Analyst",
        llm=OpenAIGPTConfig(
            chat_model="gpt-3.5-turbo",
            temperature=0.1,
            max_tokens=300,
        ),
        system_message="""You are an expert business analyst. Provide concise, 
        data-driven recommendations with clear financial justification."""
    )
    
    agent = lr.ChatAgent(agent_config)
    task = lr.Task(agent, interactive=False)
    
    print("📝 Analyzing Click & Collect case...")
    print("-" * 40)
    
    try:
        # Run analysis
        result = task.run(cc_analysis)
        
        if result and result.content:
            print("\n✅ ANALYSIS RESULT:")
            print("=" * 40)
            print(result.content)
            print("=" * 40)
            
            # Extract key decision
            if "yes" in result.content.lower() or "implement" in result.content.lower():
                print("\n🎯 DECISION: IMPLEMENT THE FEE")
            else:
                print("\n🎯 DECISION: NEEDS FURTHER ANALYSIS")
                
        else:
            print("❌ No response received")
            
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
    
    print("\n" + "=" * 80)
    print("✅ Live API test complete")

if __name__ == "__main__":
    # Check keys
    print("🔑 API Key Status:")
    print(f"  OpenAI: {'✅' if os.environ.get('OPENAI_API_KEY') else '❌'}")
    print(f"  Anthropic: {'✅' if os.environ.get('ANTHROPIC_API_KEY') else '❌'}")
    print(f"  Google: {'✅' if os.environ.get('GOOGLE_API_KEY') else '❌'}")
    
    if not os.environ.get('OPENAI_API_KEY'):
        print("\n❌ OpenAI API key not found!")
        sys.exit(1)
    
    print("\n💰 This will use ~500 tokens (cost: ~$0.001)")
    test_business_analyst_live()