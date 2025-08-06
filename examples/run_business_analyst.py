#!/usr/bin/env python3
"""
Simple script to run the Business Analyst Multi-Agent System

This script provides a quick way to test the Business Analyst system
with sample data or custom input.

Usage:
    python run_business_analyst.py
    
    Or with custom data:
    python run_business_analyst.py --data "Your business data here"
    
Requirements:
    - Set OPENAI_API_KEY environment variable
    - Or modify the script to use alternative LLM configurations
"""

import os
import sys
from typing import Optional

# Add langroid to path if running from examples directory
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import langroid as lr
from langroid.language_models.openai_gpt import OpenAIGPTConfig
from langroid.agent.special.business_analyst import (
    BusinessOrchestratorAgent,
    BusinessOrchestratorConfig,
    FinancialAnalystConfig,
    MarketResearchAnalystConfig,
)


def run_business_analyst(
    data_context: Optional[str] = None,
    analysis_prompt: Optional[str] = None,
    use_gpt35: bool = False
):
    """
    Run the Business Analyst Multi-Agent System
    
    Args:
        data_context: Business data to analyze (uses sample data if None)
        analysis_prompt: Analysis requirements (uses default if None)
        use_gpt35: Use GPT-3.5 instead of GPT-4 for lower cost
    """
    
    # Sample data if none provided
    if data_context is None:
        data_context = """
        E-Commerce Business Analysis - Q4 2024
        
        Financial Performance:
        - Revenue: $2.5M (up 15% YoY)
        - Gross Margin: 42% (industry avg: 38%)
        - Operating Expenses: $980K
        - Customer Acquisition Cost: $45
        - Customer Lifetime Value: $320
        
        Market Position:
        - Market Share: 3.2% in core segment
        - Active Customers: 28,500
        - Monthly Active Users: 12,300
        - Customer Retention Rate: 68%
        
        Operational Metrics:
        - Order Fulfillment Time: 2.3 days
        - Inventory Turnover: 8.2x
        - Website Conversion Rate: 2.8%
        - Mobile Traffic: 62%
        
        Key Challenges:
        - Rising customer acquisition costs
        - Increasing competition from major players
        - Supply chain disruptions affecting margins
        - Need for technology infrastructure upgrade
        """
    
    if analysis_prompt is None:
        analysis_prompt = """
        Perform a comprehensive business analysis including:
        1. Financial health assessment and profitability analysis
        2. Market position evaluation and competitive landscape
        3. Operational efficiency review and improvement opportunities
        4. Strategic recommendations for growth and optimization
        5. Risk assessment and mitigation strategies
        
        Focus on actionable insights and prioritized recommendations.
        """
    
    # Configure LLM
    model = "gpt-3.5-turbo" if use_gpt35 else "gpt-4"
    llm_config = OpenAIGPTConfig(
        chat_model=model,
        temperature=0.1,  # Low temperature for consistent analysis
    )
    
    print(f"🚀 Initializing Business Analyst System with {model}...")
    
    # Create orchestrator configuration
    orchestrator_config = BusinessOrchestratorConfig(
        name="Business Intelligence Orchestrator",
        llm=llm_config,
        quality_gates=True,
        comprehensive_synthesis=True,
    )
    
    # Update specialist agent configs to use the same LLM
    orchestrator_config.financial_agent_config.llm = llm_config
    orchestrator_config.market_agent_config.llm = llm_config
    orchestrator_config.operations_agent_config.llm = llm_config
    orchestrator_config.strategic_agent_config.llm = llm_config
    orchestrator_config.synthesis_agent_config.llm = llm_config
    orchestrator_config.qa_agent_config.llm = llm_config
    
    # Initialize orchestrator
    orchestrator = BusinessOrchestratorAgent(orchestrator_config)
    
    print("📊 Starting comprehensive business analysis...")
    print("-" * 60)
    
    try:
        # Execute analysis
        results = orchestrator.execute_comprehensive_analysis(
            data_context=data_context,
            analysis_prompt=analysis_prompt,
            selected_agents=None,  # Use all available agents
            analysis_focus=None    # Comprehensive analysis
        )
        
        # Display results
        print("\n✅ ANALYSIS COMPLETE")
        print("=" * 60)
        
        # Show specialist insights
        if "specialist_insights" in results:
            print("\n📈 SPECIALIST AGENT INSIGHTS:")
            print("-" * 60)
            for agent_name, insight in results["specialist_insights"].items():
                print(f"\n🤖 {agent_name.upper()}:")
                print(f"   Confidence: {insight.confidence_level}")
                print(f"   Key Findings: {len(insight.key_findings)}")
                print(f"   Recommendations: {len(insight.recommendations)}")
                
                # Show top findings
                if insight.key_findings:
                    print(f"\n   Top Findings:")
                    for i, finding in enumerate(insight.key_findings[:3], 1):
                        print(f"   {i}. {finding}")
        
        # Show synthesized insights
        if "synthesized_insight" in results:
            synthesis = results["synthesized_insight"]
            print("\n🔄 SYNTHESIZED INSIGHTS:")
            print("-" * 60)
            print(f"Confidence Level: {synthesis.confidence_level}")
            
            if synthesis.key_findings:
                print("\nIntegrated Key Findings:")
                for i, finding in enumerate(synthesis.key_findings[:5], 1):
                    print(f"{i}. {finding}")
            
            if synthesis.recommendations:
                print("\nPrioritized Recommendations:")
                for i, rec in enumerate(synthesis.recommendations[:5], 1):
                    print(f"{i}. {rec}")
        
        # Show quality validation
        if "qa_validation" in results:
            qa = results["qa_validation"]
            print("\n✔️ QUALITY VALIDATION:")
            print("-" * 60)
            if qa.supporting_data:
                print(f"Quality Score: {qa.supporting_data.get('quality_score', 'N/A')}")
                print(f"Validation Issues: {qa.supporting_data.get('validation_issues', 0)}")
            
            if qa.recommendations:
                print("\nQuality Improvements:")
                for i, rec in enumerate(qa.recommendations[:3], 1):
                    print(f"{i}. {rec}")
        
        # Show final report summary
        if "final_report" in results:
            report = results["final_report"]
            print("\n📋 EXECUTIVE SUMMARY:")
            print("-" * 60)
            
            if "executive_summary" in report:
                print(report["executive_summary"])
            
            if "strategic_recommendations" in report:
                print("\n🎯 Strategic Priorities:")
                for i, rec_info in enumerate(report["strategic_recommendations"][:3], 1):
                    if isinstance(rec_info, dict):
                        print(f"{i}. [{rec_info.get('priority', 'Medium')}] {rec_info.get('recommendation', 'N/A')}")
                        print(f"   Timeline: {rec_info.get('timeline', 'TBD')}")
                    else:
                        print(f"{i}. {rec_info}")
        
        print("\n" + "=" * 60)
        print("💡 Analysis complete! Results available for further processing.")
        
        return results
        
    except Exception as e:
        print(f"\n❌ Error during analysis: {str(e)}")
        print("\nTroubleshooting tips:")
        print("1. Ensure OPENAI_API_KEY is set in environment")
        print("2. Check your OpenAI API quota and limits")
        print("3. Try using --gpt35 flag for GPT-3.5 (lower cost)")
        print("4. Verify network connectivity")
        raise


def main():
    """Main entry point with command-line argument support"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Run the Business Analyst Multi-Agent System"
    )
    parser.add_argument(
        "--data",
        type=str,
        help="Business data to analyze (uses sample data if not provided)"
    )
    parser.add_argument(
        "--prompt",
        type=str,
        help="Analysis requirements prompt"
    )
    parser.add_argument(
        "--gpt35",
        action="store_true",
        help="Use GPT-3.5 instead of GPT-4 (lower cost)"
    )
    
    args = parser.parse_args()
    
    # Check for API key
    if not os.environ.get("OPENAI_API_KEY"):
        print("⚠️  Warning: OPENAI_API_KEY not found in environment variables")
        print("Please set it with: export OPENAI_API_KEY='your-key-here'")
        print("\nAlternatively, you can modify this script to use other LLM providers.")
        sys.exit(1)
    
    # Run the analysis
    run_business_analyst(
        data_context=args.data,
        analysis_prompt=args.prompt,
        use_gpt35=args.gpt35
    )


if __name__ == "__main__":
    main()