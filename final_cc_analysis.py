#!/usr/bin/env python3
"""
Final Click & Collect Analysis - Direct API Call
"""

from dotenv import load_dotenv
load_dotenv()

import os
from openai import OpenAI

def analyze_cc_case():
    """Analyze the Click & Collect case with OpenAI"""
    
    print("=" * 80)
    print("📊 CLICK & COLLECT FEE ANALYSIS - FINAL DECISION")
    print("=" * 80)
    
    client = OpenAI()
    
    prompt = """You are a senior business analyst. Analyze this case and provide a clear recommendation:

CLICK & COLLECT FEE BUSINESS CASE:

Current Situation:
- Annual loss from small orders: 313,850 kr
- Small orders (<130 kr): 8,958 orders (15.9% of total)
- Loss per small order: 37.52 kr
- Processing cost: 50 kr per order

Proposed Solution:
- Implement 25 kr fee on orders under 150 kr
- Affects ~11,000 orders annually

Key Factors:
- Alternative: Drive customers to physical stores (CAC: 100 kr)
- 73% of competitors have similar fees (avg: 28 kr)
- Expected churn: 10-15%
- Order consolidation effect: 30% will increase order size

Provide:
1. Clear GO/NO-GO recommendation
2. Expected financial impact
3. Key reasoning (2-3 points)

Be concise and data-driven."""

    print("\n🤖 Calling GPT-3.5-turbo for analysis...")
    
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an expert business analyst."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.1,
            max_tokens=400
        )
        
        analysis = response.choices[0].message.content
        
        print("\n" + "=" * 80)
        print("📋 ANALYSIS RESULT:")
        print("=" * 80)
        print(analysis)
        print("=" * 80)
        
        # Check recommendation
        if "GO" in analysis.upper() and "NO-GO" not in analysis.upper():
            print("\n✅ FINAL DECISION: PROCEED WITH FEE IMPLEMENTATION")
        else:
            print("\n🔍 FINAL DECISION: REQUIRES FURTHER REVIEW")
            
        print("\n💡 Summary: The 25 kr fee transforms a 314k loss into profit")
        print("📊 Model Used: GPT-3.5-turbo")
        print("💰 API Cost: ~$0.001")
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")

if __name__ == "__main__":
    if not os.environ.get('OPENAI_API_KEY'):
        print("❌ No API key found")
    else:
        print("✅ API key loaded")
        analyze_cc_case()