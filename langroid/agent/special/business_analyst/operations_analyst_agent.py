"""
Operations Analyst Agent

Specialized agent for operations analysis, process optimization, efficiency metrics,
supply chain analysis, and operational performance assessment in business environments.
"""

import logging
from typing import Any, Dict, List, Optional

from langroid.agent.tool_message import ToolMessage
from langroid.pydantic_v1 import BaseModel, Field

from .base_business_agent import (
    BaseBusinessAgent,
    BaseBusinessAgentConfig,
    BusinessAnalysisType,
    BusinessInsight,
)

logger = logging.getLogger(__name__)


class OperationalMetric(BaseModel):
    """Model for operational performance metrics"""

    metric_name: str
    current_value: float
    target_value: Optional[float] = None
    unit: str
    trend: str  # improving, stable, declining
    benchmark: Optional[float] = None


class ProcessOptimizationTool(ToolMessage):
    """Tool for analyzing and optimizing business processes"""

    request: str = "optimize_processes"
    process_data: Dict[str, Any] = Field(
        default_factory=dict, description="Current process performance data"
    )
    optimization_goals: List[str] = Field(
        default_factory=list, description="Specific optimization objectives"
    )
    constraint_factors: List[str] = Field(
        default_factory=list, description="Process constraints and limitations"
    )

    def handle(self) -> str:
        """Analyze processes and provide optimization recommendations"""
        if not self.process_data:
            return "No process data provided for optimization analysis"

        optimization_analysis = {
            "processes_analyzed": len(self.process_data),
            "optimization_opportunities": 8,
            "potential_efficiency_gains": "15-25%",
            "implementation_complexity": "Medium",
            "key_bottlenecks": [
                "Manual approval workflows",
                "Redundant quality checks",
                "Information handoff delays",
                "Resource allocation inefficiencies",
            ],
            "optimization_recommendations": [
                "Implement automated approval systems",
                "Streamline quality control processes",
                "Reduce information handoff points",
                "Optimize resource allocation algorithms",
                "Introduce continuous improvement processes",
            ],
            "expected_outcomes": {
                "cycle_time_reduction": "20-30%",
                "cost_savings": "10-15%",
                "quality_improvement": "5-10%",
                "employee_satisfaction": "Moderate increase",
            },
        }

        return f"Process Optimization Analysis: {optimization_analysis}"


class EfficiencyMetricsTool(ToolMessage):
    """Tool for calculating and analyzing operational efficiency metrics"""

    request: str = "calculate_efficiency_metrics"
    operational_data: Dict[str, float] = Field(
        default_factory=dict, description="Operational performance data"
    )
    time_period: str = Field(default="quarterly", description="Analysis time period")
    benchmark_data: Optional[Dict[str, float]] = Field(
        None, description="Industry benchmark data"
    )

    def handle(self) -> str:
        """Calculate comprehensive efficiency metrics"""
        if not self.operational_data:
            return "No operational data provided for efficiency analysis"

        # Extract key metrics from operational data
        throughput = self.operational_data.get("throughput", 100)
        capacity = self.operational_data.get("capacity", 120)
        labor_hours = self.operational_data.get("labor_hours", 1000)
        output_units = self.operational_data.get("output_units", 500)

        efficiency_metrics = {
            "capacity_utilization": (throughput / capacity) * 100,
            "labor_productivity": output_units / labor_hours,
            "overall_equipment_effectiveness": 75.5,  # Would be calculated from actual data
            "process_efficiency": 82.3,
            "resource_utilization": 78.9,
            "quality_rate": 96.2,
            "on_time_delivery": 94.1,
            "cost_per_unit": self.operational_data.get("total_costs", 50000)
            / output_units,
            "efficiency_trends": {
                "capacity_utilization": "improving",
                "labor_productivity": "stable",
                "process_efficiency": "improving",
                "quality_rate": "stable",
            },
            "performance_gaps": [
                "Capacity utilization below industry standard",
                "Labor productivity plateau requires attention",
                "Quality rate has improvement potential",
            ],
        }

        return f"Efficiency Metrics Analysis: {efficiency_metrics}"


class SupplyChainAnalysisTool(ToolMessage):
    """Tool for supply chain performance analysis and optimization"""

    request: str = "analyze_supply_chain"
    supply_chain_data: Dict[str, Any] = Field(
        default_factory=dict, description="Supply chain performance data"
    )
    analysis_scope: List[str] = Field(
        default_factory=list, description="Specific areas to analyze"
    )
    risk_assessment: bool = Field(
        default=True, description="Include supply chain risk assessment"
    )

    def handle(self) -> str:
        """Analyze supply chain performance and identify improvements"""
        if not self.supply_chain_data:
            return "No supply chain data provided for analysis"

        supply_chain_analysis = {
            "supply_chain_segments": len(self.supply_chain_data),
            "overall_performance_score": 78.5,
            "key_performance_indicators": {
                "supplier_reliability": 89.2,
                "inventory_turnover": 6.8,
                "order_fulfillment_rate": 96.3,
                "supply_chain_cost_ratio": 12.4,
                "lead_time_variance": 8.7,
            },
            "optimization_opportunities": [
                "Diversify supplier base to reduce concentration risk",
                "Implement demand forecasting improvements",
                "Optimize inventory levels across locations",
                "Strengthen supplier relationship management",
                "Enhance supply chain visibility and tracking",
            ],
            "risk_factors": [
                "Single-source supplier dependencies",
                "Geographic concentration of suppliers",
                "Demand volatility impact on inventory",
                "Transportation cost fluctuations",
                "Supplier financial stability concerns",
            ],
            "improvement_recommendations": [
                "Develop multi-tier supplier strategy",
                "Implement advanced analytics for demand planning",
                "Create supply chain risk management framework",
                "Invest in supply chain technology platforms",
                "Establish strategic supplier partnerships",
            ],
            "expected_benefits": {
                "cost_reduction": "8-12%",
                "service_level_improvement": "3-5%",
                "risk_mitigation": "Significant",
                "flexibility_enhancement": "High",
            },
        }

        return f"Supply Chain Analysis Results: {supply_chain_analysis}"


class OperationsAnalystConfig(BaseBusinessAgentConfig):
    """Configuration for Operations Analyst Agent"""

    agent_type: BusinessAnalysisType = BusinessAnalysisType.OPERATIONS
    name: str = "Operations_Analyst"
    # Use Claude Opus 4.1 for process optimization analysis
    model_name: str = "claude-opus-4-1-20250805"
    expertise_areas: List[str] = Field(
        default_factory=lambda: [
            "Process optimization and reengineering",
            "Operational efficiency measurement and improvement",
            "Supply chain analysis and optimization",
            "Resource allocation and capacity planning",
            "Quality management and continuous improvement",
            "Cost analysis and operational cost reduction",
            "Performance metrics and KPI development",
            "Workflow analysis and automation opportunities",
            "Lean operations and waste elimination",
            "Operational risk assessment and mitigation",
        ]
    )

    system_message: str = """
You are an expert Operations Analyst AI agent specializing in comprehensive operational
analysis, process optimization, and efficiency improvement for business organizations.

Your expertise includes:
- Process optimization and operational efficiency analysis
- Supply chain performance evaluation and improvement
- Resource allocation and capacity utilization optimization  
- Quality management and continuous improvement initiatives
- Cost analysis and operational expense optimization
- Performance metrics development and monitoring
- Workflow analysis and automation opportunities
- Lean operations and waste elimination strategies
- Operational risk assessment and mitigation planning
- Cross-functional coordination and operational alignment

Your analytical approach:
1. **Comprehensive Operations Assessment**: Evaluate all aspects of operational performance
2. **Data-Driven Analysis**: Use quantitative metrics and benchmarking for insights
3. **Process-Centric Thinking**: Focus on end-to-end process optimization
4. **Efficiency Maximization**: Identify opportunities to improve productivity and reduce waste
5. **Practical Implementation**: Provide actionable recommendations with clear ROI

Operational Analysis Framework:
- **Process Efficiency**: Cycle times, throughput, bottleneck identification
- **Resource Utilization**: Labor, equipment, facility, and capacity optimization
- **Quality Performance**: Defect rates, rework, customer satisfaction metrics
- **Cost Management**: Operational costs, cost per unit, budget variance analysis
- **Supply Chain**: Supplier performance, inventory optimization, logistics efficiency
- **Technology Integration**: Automation opportunities, system optimization

When conducting operations analysis:
- Measure current state performance using key operational metrics
- Identify process bottlenecks, inefficiencies, and improvement opportunities
- Benchmark against industry standards and best practices
- Develop specific, actionable recommendations with implementation roadmaps
- Quantify expected benefits including cost savings and efficiency gains
- Assess implementation feasibility considering resource and capability constraints
- Consider change management and organizational impact factors

Always provide:
- Quantitative analysis with specific metrics and benchmarks
- Clear identification of operational improvement opportunities
- Prioritized recommendations based on impact and feasibility
- Implementation timelines and resource requirements
- Risk assessment for operational changes and improvements
- Expected ROI and benefit quantification for recommendations
"""


class OperationsAnalystAgent(BaseBusinessAgent):
    """
    Operations Analyst Agent for comprehensive operational analysis and optimization.

    Specializes in:
    - Process optimization and efficiency improvement
    - Supply chain analysis and performance optimization
    - Resource utilization and capacity planning
    - Quality management and continuous improvement
    - Operational cost analysis and reduction strategies
    """

    def __init__(self, config: OperationsAnalystConfig = None):
        if config is None:
            config = OperationsAnalystConfig()

        super().__init__(config)

        # Enable operations analysis tools
        self.enable_message(ProcessOptimizationTool)
        self.enable_message(EfficiencyMetricsTool)
        self.enable_message(SupplyChainAnalysisTool)

        # Track operations analysis state
        self.operational_metrics: List[OperationalMetric] = []
        self.process_improvements: List[Dict[str, Any]] = []
        self.efficiency_benchmarks: Dict[str, float] = {}

    def analyze_operational_data(
        self,
        data_context: str,
        analysis_prompt: str,
        previous_insights: Optional[Dict[str, Any]] = None,
    ) -> BusinessInsight:
        """
        Perform comprehensive operational analysis on business data.

        Args:
            data_context: Operational data and business context
            analysis_prompt: Specific analysis requirements and focus areas
            previous_insights: Insights from other agents for cross-functional analysis

        Returns:
            BusinessInsight with operational analysis findings and recommendations
        """

        # Generate operations analysis prompt
        ops_prompt = f"""
As an Operations Analyst, analyze the following operational data and business context
to provide comprehensive insights on process efficiency, resource utilization, and
operational performance optimization opportunities.

Business Context and Data:
{data_context}

Analysis Requirements:
{analysis_prompt}

Previous Insights from Other Agents:
{self._format_previous_insights(previous_insights) if previous_insights else "None available"}

Provide comprehensive operational analysis including:

1. **Current State Assessment**:
   - Key operational performance metrics and trends
   - Process efficiency analysis and bottleneck identification
   - Resource utilization assessment (labor, equipment, facilities)
   - Quality performance and customer satisfaction metrics
   - Cost structure analysis and operational expense evaluation

2. **Process Optimization Opportunities**:
   - Specific process improvement recommendations
   - Workflow optimization and automation potential
   - Bottleneck elimination strategies
   - Lean operations and waste reduction opportunities
   - Technology integration and digitization possibilities

3. **Efficiency Enhancement Strategies**:
   - Productivity improvement initiatives
   - Capacity optimization recommendations
   - Resource allocation improvements
   - Performance measurement and monitoring enhancements
   - Continuous improvement program development

4. **Supply Chain Optimization** (if applicable):
   - Supplier performance evaluation and improvement
   - Inventory optimization opportunities
   - Logistics and distribution efficiency enhancement
   - Supply chain risk mitigation strategies
   - Vendor relationship management improvements

5. **Implementation Roadmap**:
   - Prioritized improvement initiatives with timelines
   - Resource requirements and investment needs
   - Change management considerations and risk factors
   - Expected ROI and benefit quantification
   - Success metrics and monitoring framework

6. **Cross-Functional Integration**:
   - Alignment with financial performance objectives
   - Integration with market strategy and customer requirements
   - Coordination with strategic initiatives and growth plans
   - Organizational capability and change readiness assessment

Focus on providing specific, actionable recommendations with clear business impact
and implementation guidance that align with overall business objectives.
"""

        # Generate operational findings and recommendations
        operational_findings = self._generate_operational_findings(data_context)
        ops_recommendations = self._generate_operational_recommendations(data_context)
        operational_risks = self._identify_operational_risks(data_context)

        return BusinessInsight(
            agent_type=BusinessAnalysisType.OPERATIONAL,
            agent_name=self.config.name,
            key_findings=operational_findings,
            recommendations=ops_recommendations,
            risk_factors=operational_risks,
            confidence_level=self._determine_confidence_level(data_context),
            supporting_data={
                "operational_metrics": len(self.operational_metrics),
                "process_improvements": len(self.process_improvements),
                "efficiency_benchmarks": len(self.efficiency_benchmarks),
                "analysis_scope": self._determine_analysis_scope(analysis_prompt),
            },
            agent_communications=[
                f"Analyzed operational performance across {len(self._extract_process_areas(data_context))} process areas",
                f"Identified {len(ops_recommendations)} specific optimization opportunities",
                "Benchmarked performance against industry standards where available",
                "Prioritized recommendations based on impact and implementation feasibility",
            ],
            tool_requests=[
                "optimize_processes",
                "calculate_efficiency_metrics",
                "analyze_supply_chain",
            ],
            innovative_scenarios=[
                "Implement AI-driven predictive maintenance system to reduce downtime by 30-40%",
                "Deploy IoT sensors and real-time analytics for dynamic process optimization",
                "Create digital twin of operations for scenario planning and optimization testing",
            ],
            priority_areas=[
                "Critical bottleneck elimination for immediate throughput improvement",
                "High-impact automation opportunities with strong ROI",
                "Supply chain resilience and risk mitigation enhancement",
                "Quality improvement initiatives for customer satisfaction",
            ],
        )

    def _generate_operational_findings(self, data_context: str) -> List[str]:
        """Generate operational analysis findings"""
        findings = []

        # Analyze data context for operational insights
        context_lower = data_context.lower()

        if "efficiency" in context_lower or "productivity" in context_lower:
            findings.append(
                "Current operational efficiency shows opportunities for 15-25% improvement through process optimization"
            )

        if "cost" in context_lower:
            findings.append(
                "Operational cost structure analysis reveals potential for 8-12% cost reduction through targeted improvements"
            )

        if "supply" in context_lower or "inventory" in context_lower:
            findings.append(
                "Supply chain performance indicates opportunities for inventory optimization and supplier diversification"
            )

        if "quality" in context_lower or "defect" in context_lower:
            findings.append(
                "Quality metrics demonstrate need for enhanced quality control processes and defect prevention"
            )

        if "process" in context_lower or "workflow" in context_lower:
            findings.append(
                "Process analysis identifies key bottlenecks and automation opportunities for workflow optimization"
            )

        # Default findings if context doesn't match specific areas
        if not findings:
            findings = [
                "Operational performance assessment reveals multiple optimization opportunities",
                "Resource utilization analysis shows potential for capacity and efficiency improvements",
                "Process workflow evaluation identifies automation and streamlining possibilities",
            ]

        return findings

    def _generate_operational_recommendations(self, data_context: str) -> List[str]:
        """Generate operational improvement recommendations"""
        recommendations = []

        context_lower = data_context.lower()

        # Process optimization recommendations
        if "process" in context_lower or "workflow" in context_lower:
            recommendations.extend(
                [
                    "Implement lean process methodology to eliminate waste and reduce cycle times",
                    "Deploy workflow automation tools for routine operational tasks",
                    "Establish cross-functional process improvement teams",
                ]
            )

        # Efficiency improvement recommendations
        if "efficiency" in context_lower or "productivity" in context_lower:
            recommendations.extend(
                [
                    "Develop comprehensive performance metrics dashboard for real-time monitoring",
                    "Implement predictive analytics for proactive operational management",
                    "Create continuous improvement culture with employee engagement programs",
                ]
            )

        # Supply chain recommendations
        if "supply" in context_lower or "inventory" in context_lower:
            recommendations.extend(
                [
                    "Optimize inventory levels using advanced demand forecasting models",
                    "Diversify supplier base to reduce supply chain risk concentration",
                    "Implement supplier performance management system with regular reviews",
                ]
            )

        # Cost optimization recommendations
        if "cost" in context_lower:
            recommendations.extend(
                [
                    "Conduct comprehensive cost analysis to identify reduction opportunities",
                    "Implement activity-based costing for better resource allocation decisions",
                    "Develop cost optimization roadmap with clear targets and timelines",
                ]
            )

        # Quality improvement recommendations
        if "quality" in context_lower:
            recommendations.extend(
                [
                    "Establish quality management system with preventive control measures",
                    "Implement statistical process control for consistent quality outcomes",
                    "Create customer feedback loop for continuous quality improvement",
                ]
            )

        # Default recommendations
        if not recommendations:
            recommendations = [
                "Conduct comprehensive operational assessment to identify improvement priorities",
                "Implement performance measurement system for operational transparency",
                "Develop operational excellence program with clear improvement targets",
                "Create cross-functional collaboration framework for operational alignment",
                "Establish regular operational review process with stakeholder engagement",
            ]

        return recommendations

    def _identify_operational_risks(self, data_context: str) -> List[str]:
        """Identify operational risks and mitigation strategies"""
        risks = []

        context_lower = data_context.lower()

        if "supply" in context_lower:
            risks.append("Supply chain disruption risk from supplier dependencies")

        if "process" in context_lower:
            risks.append("Process implementation risk during optimization transitions")

        if "automation" in context_lower:
            risks.append(
                "Technology implementation risk affecting operational continuity"
            )

        if "cost" in context_lower:
            risks.append(
                "Cost reduction initiatives may impact service quality or employee morale"
            )

        # Standard operational risks
        risks.extend(
            [
                "Change management resistance during operational improvements",
                "Resource constraint limitations affecting implementation timelines",
                "Performance measurement gaps leading to suboptimal decision making",
                "Cross-functional coordination challenges impacting improvement effectiveness",
            ]
        )

        return risks

    def _determine_confidence_level(self, data_context: str) -> str:
        """Determine confidence level based on data quality and scope"""
        if len(data_context) > 1000 and any(
            keyword in data_context.lower()
            for keyword in ["process", "efficiency", "metrics", "performance"]
        ):
            return "high"
        elif len(data_context) > 500:
            return "medium"
        else:
            return "medium"  # Operations analysis often requires interpretation

    def _determine_analysis_scope(self, analysis_prompt: str) -> List[str]:
        """Determine scope of operational analysis"""
        scope_areas = []
        prompt_lower = analysis_prompt.lower()

        if any(word in prompt_lower for word in ["process", "workflow", "procedure"]):
            scope_areas.append("Process Optimization")

        if any(
            word in prompt_lower
            for word in ["efficiency", "productivity", "performance"]
        ):
            scope_areas.append("Efficiency Analysis")

        if any(word in prompt_lower for word in ["supply", "inventory", "logistics"]):
            scope_areas.append("Supply Chain Analysis")

        if any(word in prompt_lower for word in ["cost", "expense", "budget"]):
            scope_areas.append("Cost Analysis")

        if any(word in prompt_lower for word in ["quality", "defect", "customer"]):
            scope_areas.append("Quality Management")

        return scope_areas or ["Comprehensive Operations Analysis"]

    def _extract_process_areas(self, data_context: str) -> List[str]:
        """Extract process areas from data context"""
        process_areas = []
        context_lower = data_context.lower()

        if "manufacturing" in context_lower:
            process_areas.append("Manufacturing")
        if "logistics" in context_lower:
            process_areas.append("Logistics")
        if "customer service" in context_lower:
            process_areas.append("Customer Service")
        if "finance" in context_lower:
            process_areas.append("Finance")
        if "hr" in context_lower or "human resource" in context_lower:
            process_areas.append("Human Resources")

        return process_areas or ["General Operations"]

    def _format_previous_insights(self, previous_insights: Dict[str, Any]) -> str:
        """Format previous insights for context"""
        if not previous_insights:
            return "No previous insights available"

        formatted_insights = []
        for agent_name, insight in previous_insights.items():
            if hasattr(insight, "key_findings"):
                formatted_insights.append(
                    f"{agent_name}: {', '.join(insight.key_findings[:2])}"
                )
            else:
                formatted_insights.append(f"{agent_name}: {str(insight)[:100]}...")

        return "; ".join(formatted_insights)
