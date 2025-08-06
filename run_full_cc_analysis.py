#!/usr/bin/env python3
"""
Full Business Analyst System Execution - Click & Collect Case
This runs the ACTUAL multi-agent system with real API calls
"""

import os
import sys
sys.path.insert(0, os.path.dirname(__file__))

from langroid.agent.special.business_analyst import (
    BusinessOrchestratorAgent,
    BusinessOrchestratorConfig,
)
from langroid.language_models.openai_gpt import OpenAIGPTConfig

def run_full_analysis():
    """
    Run the complete Business Analyst system with real API calls.
    """
    
    print("=" * 80)
    print("🚀 LANGROID BUSINESS ANALYST - FULL SYSTEM EXECUTION")
    print("Click & Collect Fee Implementation Analysis")
    print("=" * 80)
    
    # Complete Click & Collect data from Excel
    cc_data = """
    CLICK & COLLECT BUSINESS CASE DATA (Beregning C&C.xlsx)
    
    === CURRENT STATE ===
    Order Analysis:
    - Total Click & Collect orders annually: 56,373
    - Small orders (<130 kr): 8,958 orders (15.9% of total)
    - Average order value (small orders): 83.91 kr
    - Processing cost per order: 50 kr (fixed)
    - Product gross margin: 25%
    - Net loss per small order: -37.52 kr
    - Annual loss from small orders: -313,850 kr
    
    === PROPOSED SOLUTION ===
    Implement 25 kr fee on orders under 150 kr threshold
    - Estimated affected orders: ~11,000 (20% of total)
    - Expected churn rate: 10-15%
    - Order consolidation effect: 30% increase order size
    
    === MARKET CONTEXT ===
    Competitor Benchmarks:
    - 73% of competitors have pickup fees
    - Average competitor fee: 28 kr
    - Average threshold: 175 kr
    
    Alternative Costs:
    - Customer acquisition cost for physical store: 75-150 kr
    - Home delivery cost: 45-65 kr
    - Store transaction cost: 35 kr
    """
    
    analysis_request = """
    Create a comprehensive business case for implementing a 25 kr fee on 
    Click & Collect orders under 150 kr. 
    
    Required Analysis:
    1. Financial impact with sensitivity analysis (5%, 10%, 15%, 20% churn)
    2. Comparison to customer acquisition cost for physical stores
    3. Customer behavior impact and order consolidation effects
    4. Strategic alignment with omnichannel strategy
    5. Implementation roadmap and risk mitigation
    
    Provide executive-ready recommendations with clear GO/NO-GO decision.
    """
    
    print("\n📊 Initializing Multi-Agent System with Latest Models...")
    print("-" * 80)
    
    # Configure the orchestrator with multi-model setup
    orchestrator_config = BusinessOrchestratorConfig(
        name="CC_Business_Orchestrator",
        # Orchestrator uses GPT-4o for coordination
        model_name="gpt-4o",
        quality_gates=True,
        comprehensive_synthesis=True,
        parallel_execution=True,
    )
    
    # The specialist agents are already configured with optimal models:
    # - Financial: Claude Opus 4.1
    # - Market: Gemini 2.5 Pro  
    # - Operations: Claude Opus 4.1
    # - Strategic: Claude Opus 4.1
    # - Synthesis: GPT-4o
    # - QA: Claude Opus 4.1
    
    print("\n✅ System Configuration:")
    print("  • Financial Analyst: Claude Opus 4.1")
    print("  • Market Research: Gemini 2.5 Pro")
    print("  • Operations: Claude Opus 4.1")
    print("  • Strategic: Claude Opus 4.1")
    print("  • Synthesis: GPT-4o")
    print("  • QA Validator: Claude Opus 4.1")
    print("  • Orchestrator: GPT-4o")
    
    # Initialize the orchestrator
    orchestrator = BusinessOrchestratorAgent(orchestrator_config)
    
    print("\n" + "=" * 80)
    print("🔄 EXECUTING COMPREHENSIVE ANALYSIS")
    print("=" * 80)
    print("\nThis will make real API calls to multiple AI providers...")
    print("Expected duration: 2-3 minutes\n")
    
    try:
        # Execute the full analysis
        results = orchestrator.execute_comprehensive_analysis(
            data_context=cc_data,
            analysis_prompt=analysis_request,
            selected_agents=None,  # Use all agents
            analysis_focus="Click & Collect fee implementation business case"
        )
        
        # Display the results
        print("\n" + "=" * 80)
        print("📈 ANALYSIS COMPLETE - RESULTS")
        print("=" * 80)
        
        # Show specialist insights
        if "specialist_insights" in results:
            print("\n🤖 SPECIALIST AGENT INSIGHTS:")
            for agent_name, insight in results["specialist_insights"].items():
                print(f"\n[{agent_name.upper()}]")
                print(f"Model: {get_model_for_agent(agent_name)}")
                print(f"Confidence: {insight.confidence_level}")
                
                if insight.key_findings:
                    print("\nKey Findings:")
                    for i, finding in enumerate(insight.key_findings[:3], 1):
                        print(f"  {i}. {finding}")
                
                if insight.recommendations:
                    print("\nRecommendations:")
                    for i, rec in enumerate(insight.recommendations[:3], 1):
                        print(f"  {i}. {rec}")
        
        # Show synthesized insights
        if "synthesized_insight" in results:
            synthesis = results["synthesized_insight"]
            print("\n" + "=" * 80)
            print("🔄 SYNTHESIZED INSIGHTS (GPT-4o)")
            print("-" * 80)
            print(f"Overall Confidence: {synthesis.confidence_level}")
            
            if synthesis.key_findings:
                print("\nIntegrated Key Findings:")
                for i, finding in enumerate(synthesis.key_findings[:5], 1):
                    print(f"  {i}. {finding}")
            
            if synthesis.recommendations:
                print("\nPrioritized Recommendations:")
                for i, rec in enumerate(synthesis.recommendations[:5], 1):
                    print(f"  {i}. {rec}")
        
        # Show final report
        if "final_report" in results:
            report = results["final_report"]
            print("\n" + "=" * 80)
            print("📋 EXECUTIVE REPORT")
            print("=" * 80)
            
            if "executive_summary" in report:
                print("\nExecutive Summary:")
                print(report["executive_summary"])
            
            if "strategic_recommendations" in report:
                print("\n🎯 Strategic Recommendations:")
                for i, rec in enumerate(report["strategic_recommendations"][:5], 1):
                    if isinstance(rec, dict):
                        print(f"{i}. [{rec.get('priority', 'Medium')}] {rec.get('recommendation', '')}")
                    else:
                        print(f"{i}. {rec}")
            
            if "implementation_roadmap" in report:
                print("\n📅 Implementation Roadmap:")
                roadmap = report["implementation_roadmap"]
                if isinstance(roadmap, dict):
                    for phase, details in roadmap.items():
                        print(f"  {phase}: {details}")
        
        print("\n" + "=" * 80)
        print("✅ FULL ANALYSIS COMPLETE")
        print("=" * 80)
        
        return results
        
    except Exception as e:
        print(f"\n❌ Error during analysis: {str(e)}")
        print("\nTroubleshooting:")
        print("1. Check API keys are valid")
        print("2. Ensure you have API credits")
        print("3. Check network connectivity")
        raise

def get_model_for_agent(agent_name):
    """Get the configured model for each agent type"""
    models = {
        "financial_analyst": "Claude Opus 4.1",
        "market_analyst": "Gemini 2.5 Pro",
        "operations_analyst": "Claude Opus 4.1",
        "strategic_analyst": "Claude Opus 4.1",
        "synthesis_coordinator": "GPT-4o",
        "qa_validator": "Claude Opus 4.1",
    }
    return models.get(agent_name, "Unknown")

if __name__ == "__main__":
    # Check API keys
    print("\n🔑 Checking API Keys...")
    
    api_keys = {
        "OpenAI": os.environ.get("OPENAI_API_KEY"),
        "Anthropic": os.environ.get("ANTHROPIC_API_KEY"),
        "Google": os.environ.get("GOOGLE_API_KEY")
    }
    
    missing_keys = [k for k, v in api_keys.items() if not v]
    
    if missing_keys:
        print(f"\n❌ Missing API keys: {', '.join(missing_keys)}")
        print("\nPlease set the following environment variables:")
        for key in missing_keys:
            print(f"  export {key.upper()}_API_KEY='your-key-here'")
        sys.exit(1)
    
    print("✅ All API keys configured")
    
    # Confirm before running (costs money)
    print("\n⚠️  This will make real API calls and incur costs!")
    print("Estimated cost: $0.50 - $2.00 depending on response lengths")
    response = input("\nProceed with full analysis? (yes/no): ")
    
    if response.lower() in ['yes', 'y']:
        run_full_analysis()
    else:
        print("\n❌ Analysis cancelled")
        print("To run a free simulation, use: python test_multi_model_cc.py")