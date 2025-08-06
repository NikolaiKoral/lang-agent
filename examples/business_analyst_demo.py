#!/usr/bin/env python3
"""
Business Analyst Multi-Agent System Demo

Comprehensive demonstration of the Langroid Business Analyst system featuring:
- Multi-agent collaboration and coordination
- Specialist agent analysis (Financial, Market Research, etc.)
- Advanced synthesis and quality validation
- Interactive business analysis workflow

This demo showcases the enhanced capabilities compared to the original React-based tool,
leveraging Langroid's multi-agent architecture for superior business intelligence.

Usage:
    python business_analyst_demo.py
    
Requirements:
    - Langroid with business_analyst module
    - OpenAI API key (set in environment or config)
    - Optional: MCP servers for enhanced capabilities
"""

import os
import sys
import logging
from typing import Dict, Any, List, Optional
import json
from datetime import datetime

# Add langroid to path if running from examples directory
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import langroid as lr
from langroid.language_models.openai_gpt import OpenAIGPTConfig
from langroid.agent.special.business_analyst import (
    BusinessOrchestratorAgent,
    BusinessOrchestratorConfig,
)
from langroid.agent.special.business_analyst.tools.data_foundation_tool import (
    DataFoundationTool,
)

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


class BusinessAnalystDemo:
    """
    Comprehensive demo of the Business Analyst Multi-Agent System.

    Demonstrates:
    - Data foundation building and analysis
    - Multi-agent specialist analysis coordination
    - Cross-agent synthesis and integration
    - Quality validation and improvement
    - Executive-ready reporting and recommendations
    """

    def __init__(self):
        """Initialize the demo with sample data and configurations"""
        self.sample_data = self._load_sample_data()
        self.orchestrator = self._setup_orchestrator()
        self.demo_scenarios = self._define_demo_scenarios()

    def _load_sample_data(self) -> Dict[str, str]:
        """Load sample business data for demonstration"""
        return {
            "ecommerce_data": """
Click & Collect Order Analysis - Q4 2024
Store,Total Orders,Orders Under 130kr,Percentage,Revenue,Avg Order Value
Copenhagen Central,2847,1254,44.1%,428750kr,150.6kr
Aarhus Store,1923,987,51.3%,289450kr,150.5kr
Odense Store,1456,698,47.9%,218400kr,150.0kr
Aalborg Store,1134,623,54.9%,170100kr,150.0kr
Esbjerg Store,892,445,49.9%,133800kr,150.0kr

Summary Statistics:
- Total Click & Collect orders: 8252
- Orders under 130kr: 4007 (48.6%)
- Total revenue: 1,240,500kr
- Average order value: 150.3kr
- Web-to-store fulfillment rate: 94.2%
- Customer satisfaction: 4.3/5.0

Key Performance Indicators:
- Order processing time: 2.3 hours average
- Inventory accuracy: 97.8%
- Customer pickup rate: 91.2%
- Cost per order: 23.4kr
""",
            "financial_data": """
Financial Performance Analysis - 2024
Quarter,Revenue,Costs,Gross Profit,Operating Expenses,Net Profit,Margin
Q1,2450000kr,1470000kr,980000kr,650000kr,330000kr,13.5%
Q2,2680000kr,1608000kr,1072000kr,670000kr,402000kr,15.0%
Q3,2590000kr,1554000kr,1036000kr,685000kr,351000kr,13.5%
Q4,2890000kr,1734000kr,1156000kr,720000kr,436000kr,15.1%

Key Financial Metrics:
- Annual Revenue: 10,610,000kr (+12.3% YoY)
- Annual Net Profit: 1,519,000kr (+18.7% YoY)
- Average Gross Margin: 40.1%
- Average Net Margin: 14.3%
- ROI on Digital Investments: 28.4%
- Working Capital: 2,340,000kr
- Debt-to-Equity Ratio: 0.34
- Current Ratio: 2.1
""",
            "market_data": """
Danish Retail Market Analysis - 2024
Market Segment,Size (DKK),Growth Rate,Our Share,Competition Level
Click & Collect,8.4B kr,23.1%,2.3%,High
Online Retail,45.2B kr,15.7%,1.1%,Very High
Physical Stores,156.8B kr,2.3%,0.8%,High
Omnichannel,89.3B kr,18.9%,1.4%,High

Customer Segments:
- Digital-first customers: 34% (growing 25% annually)
- Traditional shoppers: 41% (declining 5% annually)  
- Hybrid customers: 25% (growing 18% annually)

Competitive Landscape:
- Market Leader: 18.4% share, strong digital presence
- Second Player: 12.7% share, traditional focus
- Third Player: 8.9% share, price-focused
- Our Position: 1.4% share, omnichannel strength

Growth Drivers:
- Mobile commerce adoption
- Sustainability preferences
- Convenience-focused shopping
- Social commerce emergence
""",
        }

    def _setup_orchestrator(self) -> BusinessOrchestratorAgent:
        """Setup the business orchestrator with optimal configuration"""

        # Configure LLM for demo (using mock or actual based on availability)
        llm_config = OpenAIGPTConfig(
            chat_model="gpt-4",
            temperature=0.1,
            max_tokens=2000,
        )

        # Configure orchestrator
        orchestrator_config = BusinessOrchestratorConfig(
            name="Business Intelligence Orchestrator",
            llm=llm_config,
            parallel_execution=False,  # Sequential for better coordination
            quality_gates=True,
            comprehensive_synthesis=True,
        )

        orchestrator = BusinessOrchestratorAgent(orchestrator_config)

        logger.info("Business Orchestrator initialized successfully")
        return orchestrator

    def _define_demo_scenarios(self) -> Dict[str, Dict[str, Any]]:
        """Define comprehensive demo scenarios"""
        return {
            "ecommerce_optimization": {
                "name": "E-commerce Operations Optimization",
                "data_key": "ecommerce_data",
                "analysis_prompt": """
Analyze our Click & Collect operations to identify optimization opportunities and strategic recommendations.

Focus areas:
1. Revenue optimization and pricing strategy
2. Operational efficiency improvements  
3. Customer experience enhancement
4. Market expansion opportunities
5. Cost reduction initiatives

Provide comprehensive analysis with:
- Financial impact assessment
- Market positioning recommendations
- Operational improvement strategies
- Risk assessment and mitigation
- Implementation roadmap with priorities

Consider both short-term improvements and long-term strategic positioning.
""",
                "expected_agents": [
                    "financial_analyst",
                    "market_analyst",
                    "synthesis_coordinator",
                    "qa_validator",
                ],
                "success_criteria": [
                    "financial_analysis",
                    "market_insights",
                    "synthesis_quality",
                    "qa_validation",
                ],
            },
            "financial_performance": {
                "name": "Financial Performance Analysis",
                "data_key": "financial_data",
                "analysis_prompt": """
Conduct comprehensive financial performance analysis and strategic financial planning.

Analysis scope:
1. Profitability analysis and margin optimization
2. Growth sustainability assessment
3. Investment prioritization and ROI analysis
4. Working capital optimization
5. Financial risk assessment and management

Deliverables required:
- Financial health assessment with benchmarking
- Growth scenario modeling and forecasting
- Strategic investment recommendations
- Risk-adjusted financial planning
- KPI framework for ongoing monitoring

Focus on actionable recommendations with quantified impact projections.
""",
                "expected_agents": [
                    "financial_analyst",
                    "synthesis_coordinator",
                    "qa_validator",
                ],
                "success_criteria": [
                    "financial_modeling",
                    "risk_assessment",
                    "recommendation_quality",
                ],
            },
            "market_expansion": {
                "name": "Market Expansion Strategy",
                "data_key": "market_data",
                "analysis_prompt": """
Develop comprehensive market expansion strategy based on current market position and opportunities.

Strategic focus:
1. Market opportunity assessment and sizing
2. Competitive positioning and differentiation
3. Customer segment expansion strategies
4. Channel optimization and development
5. Growth investment prioritization

Required analysis:
- TAM/SAM/SOM analysis with growth projections
- Competitive landscape mapping and positioning
- Customer journey optimization recommendations
- Go-to-market strategy for new segments
- Resource allocation and investment planning

Provide both organic growth and strategic partnership opportunities.
""",
                "expected_agents": [
                    "market_analyst",
                    "financial_analyst",
                    "synthesis_coordinator",
                    "qa_validator",
                ],
                "success_criteria": [
                    "market_analysis",
                    "growth_strategy",
                    "competitive_intelligence",
                ],
            },
        }

    def run_demo(
        self, scenario_name: Optional[str] = None, interactive: bool = True
    ) -> Dict[str, Any]:
        """
        Run the business analyst demo.

        Args:
            scenario_name: Specific scenario to run (None for all)
            interactive: Whether to run in interactive mode

        Returns:
            Demo results with analysis outputs and performance metrics
        """

        print("\n" + "=" * 80)
        print("🚀 LANGROID BUSINESS ANALYST MULTI-AGENT SYSTEM DEMO")
        print("=" * 80)
        print("\nEnhanced Business Intelligence with Multi-Agent Collaboration")
        print(
            "Featuring: Financial Analysis, Market Research, Synthesis & QA Validation"
        )
        print("\n" + "-" * 80)

        demo_results = {
            "demo_start_time": datetime.now().isoformat(),
            "scenarios_executed": [],
            "performance_metrics": {},
            "analysis_outputs": {},
            "demo_summary": {},
        }

        try:
            # Run specific scenario or all scenarios
            scenarios_to_run = (
                [scenario_name] if scenario_name else list(self.demo_scenarios.keys())
            )

            for scenario in scenarios_to_run:
                if scenario not in self.demo_scenarios:
                    logger.warning(f"Scenario '{scenario}' not found, skipping")
                    continue

                print(
                    f"\n📊 Executing Scenario: {self.demo_scenarios[scenario]['name']}"
                )
                print("-" * 60)

                scenario_result = self._execute_scenario(scenario, interactive)
                demo_results["scenarios_executed"].append(scenario)
                demo_results["analysis_outputs"][scenario] = scenario_result

                if interactive:
                    self._display_scenario_results(scenario, scenario_result)
                    input("\nPress Enter to continue to next scenario...")

            # Generate demo summary
            demo_results["demo_summary"] = self._generate_demo_summary(demo_results)
            demo_results["demo_end_time"] = datetime.now().isoformat()

            self._display_demo_summary(demo_results)

            return demo_results

        except Exception as e:
            logger.error(f"Demo execution failed: {str(e)}")
            demo_results["error"] = str(e)
            return demo_results

    def _execute_scenario(
        self, scenario_name: str, interactive: bool = True
    ) -> Dict[str, Any]:
        """Execute a specific demo scenario"""

        scenario = self.demo_scenarios[scenario_name]
        data_context = self.sample_data[scenario["data_key"]]
        analysis_prompt = scenario["analysis_prompt"]

        scenario_start_time = datetime.now()

        try:
            print(f"🔄 Initializing multi-agent analysis workflow...")

            # Build data foundation first
            print("📋 Phase 1: Building data foundation...")
            data_foundation_tool = DataFoundationTool(
                data_content=data_context,
                analysis_context=analysis_prompt[:500],
                include_recommendations=True,
            )
            foundation_result = data_foundation_tool.handle()

            print("✅ Data foundation completed")
            if interactive:
                print(
                    f"   Foundation Quality: {json.loads(foundation_result.split(': ', 1)[1])['foundation_quality']}"
                )

            # Execute comprehensive analysis
            print("🤖 Phase 2-5: Executing multi-agent analysis...")
            analysis_results = self.orchestrator.execute_comprehensive_analysis(
                data_context=data_context,
                analysis_prompt=analysis_prompt,
                selected_agents=scenario.get("expected_agents"),
                analysis_focus=scenario_name,
            )

            scenario_end_time = datetime.now()
            execution_time = (scenario_end_time - scenario_start_time).total_seconds()

            scenario_result = {
                "scenario_name": scenario["name"],
                "execution_time_seconds": execution_time,
                "data_foundation": foundation_result,
                "analysis_results": analysis_results,
                "success_metrics": self._calculate_success_metrics(
                    analysis_results, scenario
                ),
                "timestamp": scenario_end_time.isoformat(),
            }

            print(f"✅ Scenario completed in {execution_time:.1f} seconds")
            return scenario_result

        except Exception as e:
            logger.error(f"Scenario {scenario_name} failed: {str(e)}")
            return {
                "scenario_name": scenario["name"],
                "error": str(e),
                "timestamp": datetime.now().isoformat(),
            }

    def _calculate_success_metrics(
        self, analysis_results: Dict[str, Any], scenario: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Calculate success metrics for scenario execution"""

        success_metrics = {
            "analysis_completed": "status" not in analysis_results
            or analysis_results.get("status") != "failed",
            "agents_executed": len(analysis_results.get("specialist_insights", {})),
            "synthesis_quality": "synthesized_insight" in analysis_results,
            "qa_validation_completed": "qa_validation" in analysis_results,
            "final_report_generated": "final_report" in analysis_results,
            "overall_success_score": 0.0,
        }

        # Calculate overall success score
        success_count = sum(
            1 for v in success_metrics.values() if isinstance(v, bool) and v
        )
        total_criteria = sum(1 for v in success_metrics.values() if isinstance(v, bool))
        success_metrics["overall_success_score"] = (
            (success_count / total_criteria) * 100 if total_criteria > 0 else 0
        )

        return success_metrics

    def _display_scenario_results(
        self, scenario_name: str, scenario_result: Dict[str, Any]
    ) -> None:
        """Display results for a completed scenario"""

        print(f"\n📈 Results for {scenario_result['scenario_name']}")
        print("=" * 60)

        if "error" in scenario_result:
            print(f"❌ Scenario failed: {scenario_result['error']}")
            return

        # Display success metrics
        success_metrics = scenario_result.get("success_metrics", {})
        print(
            f"⏱️  Execution Time: {scenario_result.get('execution_time_seconds', 0):.1f} seconds"
        )
        print(
            f"📊 Success Score: {success_metrics.get('overall_success_score', 0):.1f}%"
        )
        print(f"🤖 Agents Executed: {success_metrics.get('agents_executed', 0)}")

        # Display key analysis outputs
        analysis_results = scenario_result.get("analysis_results", {})

        if "specialist_insights" in analysis_results:
            print(f"\n🔍 Specialist Agent Insights:")
            for agent_name, insight in analysis_results["specialist_insights"].items():
                print(
                    f"   • {agent_name}: {len(insight.key_findings)} findings, {len(insight.recommendations)} recommendations"
                )

        if "synthesized_insight" in analysis_results:
            synthesized = analysis_results["synthesized_insight"]
            print(f"\n🔄 Synthesis Results:")
            print(f"   • Key Findings: {len(synthesized.key_findings)}")
            print(f"   • Recommendations: {len(synthesized.recommendations)}")
            print(f"   • Confidence Level: {synthesized.confidence_level}")

        if "qa_validation" in analysis_results:
            qa_result = analysis_results["qa_validation"]
            print(f"\n✅ Quality Validation:")
            print(
                f"   • Quality Score: {qa_result.supporting_data.get('quality_score', 'N/A')}"
            )
            print(
                f"   • Issues Identified: {qa_result.supporting_data.get('validation_issues', 0)}"
            )

        # Display sample recommendations
        if "final_report" in analysis_results:
            final_report = analysis_results["final_report"]
            print(f"\n📋 Top Strategic Recommendations:")
            strategic_recs = final_report.get("strategic_recommendations", [])
            for i, rec in enumerate(strategic_recs[:3], 1):
                if isinstance(rec, dict):
                    print(
                        f"   {i}. {rec.get('recommendation', 'N/A')} (Priority: {rec.get('priority', 'N/A')})"
                    )
                else:
                    print(f"   {i}. {rec}")

    def _generate_demo_summary(self, demo_results: Dict[str, Any]) -> Dict[str, Any]:
        """Generate comprehensive demo summary"""

        total_scenarios = len(demo_results["scenarios_executed"])
        successful_scenarios = 0
        total_execution_time = 0.0
        total_agents_executed = 0

        for scenario_name in demo_results["scenarios_executed"]:
            scenario_result = demo_results["analysis_outputs"][scenario_name]
            if "error" not in scenario_result:
                successful_scenarios += 1
                total_execution_time += scenario_result.get("execution_time_seconds", 0)
                success_metrics = scenario_result.get("success_metrics", {})
                total_agents_executed += success_metrics.get("agents_executed", 0)

        summary = {
            "total_scenarios": total_scenarios,
            "successful_scenarios": successful_scenarios,
            "success_rate": (
                (successful_scenarios / total_scenarios) * 100
                if total_scenarios > 0
                else 0
            ),
            "total_execution_time": total_execution_time,
            "average_execution_time": (
                total_execution_time / successful_scenarios
                if successful_scenarios > 0
                else 0
            ),
            "total_agents_executed": total_agents_executed,
            "average_agents_per_scenario": (
                total_agents_executed / successful_scenarios
                if successful_scenarios > 0
                else 0
            ),
            "demo_capabilities_demonstrated": [
                "Multi-agent coordination and workflow management",
                "Specialist agent analysis (Financial, Market Research)",
                "Cross-agent synthesis and insight integration",
                "Quality assurance and validation processes",
                "Executive-ready reporting and recommendations",
                "Real-time progress tracking and monitoring",
            ],
        }

        return summary

    def _display_demo_summary(self, demo_results: Dict[str, Any]) -> None:
        """Display comprehensive demo summary"""

        print("\n" + "=" * 80)
        print("📊 DEMO SUMMARY - LANGROID BUSINESS ANALYST SYSTEM")
        print("=" * 80)

        summary = demo_results["demo_summary"]

        print(f"\n🎯 Performance Metrics:")
        print(f"   • Scenarios Executed: {summary['total_scenarios']}")
        print(f"   • Success Rate: {summary['success_rate']:.1f}%")
        print(
            f"   • Total Execution Time: {summary['total_execution_time']:.1f} seconds"
        )
        print(
            f"   • Average Time per Scenario: {summary['average_execution_time']:.1f} seconds"
        )
        print(f"   • Total Agent Executions: {summary['total_agents_executed']}")

        print(f"\n🚀 Capabilities Demonstrated:")
        for capability in summary["demo_capabilities_demonstrated"]:
            print(f"   ✅ {capability}")

        print(f"\n💡 Key Advantages over Original React Tool:")
        advantages = [
            "True multi-agent collaboration (not just API calls)",
            "Sophisticated agent-to-agent communication",
            "Built-in quality assurance and validation",
            "Advanced synthesis and conflict resolution",
            "Extensible architecture with MCP tool integration",
            "Enterprise-grade workflow management",
            "Comprehensive progress tracking and monitoring",
        ]

        for advantage in advantages:
            print(f"   🔹 {advantage}")

        print(f"\n🎉 Demo completed successfully!")
        print(f"   Start Time: {demo_results['demo_start_time']}")
        print(f"   End Time: {demo_results['demo_end_time']}")
        print("\n" + "=" * 80)


def main():
    """Main demo execution function"""

    # Initialize demo
    demo = BusinessAnalystDemo()

    # Check for interactive mode
    interactive = "--non-interactive" not in sys.argv

    # Check for specific scenario
    scenario = None
    for arg in sys.argv[1:]:
        if arg.startswith("--scenario="):
            scenario = arg.split("=", 1)[1]

    # Run demo
    try:
        results = demo.run_demo(scenario_name=scenario, interactive=interactive)

        # Save results if requested
        if "--save-results" in sys.argv:
            output_file = f"business_analyst_demo_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            with open(output_file, "w") as f:
                json.dump(results, f, indent=2, default=str)
            print(f"\n💾 Results saved to: {output_file}")

        return 0

    except KeyboardInterrupt:
        print("\n\n⏹️  Demo interrupted by user")
        return 1
    except Exception as e:
        print(f"\n❌ Demo failed: {str(e)}")
        logger.exception("Demo execution failed")
        return 1


if __name__ == "__main__":
    """
    Run the Business Analyst Demo

    Usage examples:
        python business_analyst_demo.py
        python business_analyst_demo.py --scenario=ecommerce_optimization
        python business_analyst_demo.py --non-interactive --save-results
    """

    print(
        """
╔════════════════════════════════════════════════════════════════════════════════╗
║                    LANGROID BUSINESS ANALYST SYSTEM DEMO                       ║
║                                                                                ║
║  Enhanced Multi-Agent Business Intelligence Framework                          ║
║  Featuring: Financial Analysis, Market Research, Synthesis & QA Validation    ║
║                                                                                ║
║  🚀 Advanced capabilities beyond the original React-based tool:               ║
║     • True multi-agent collaboration and communication                        ║
║     • Sophisticated workflow orchestration and management                     ║
║     • Built-in quality assurance and validation processes                     ║
║     • Extensible architecture with MCP tool integration                       ║
║     • Enterprise-grade analysis and reporting capabilities                    ║
╚════════════════════════════════════════════════════════════════════════════════╝
    """
    )

    exit_code = main()
    sys.exit(exit_code)
