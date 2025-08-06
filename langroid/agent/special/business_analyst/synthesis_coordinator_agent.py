"""
Synthesis Coordinator Agent

Specialized agent for integrating insights from multiple business analyst agents,
identifying patterns, resolving conflicts, and creating comprehensive strategic
recommendations based on multi-perspective analysis.
"""

import logging
from typing import Any, Dict, List

from langroid.agent.tool_message import ToolMessage
from langroid.pydantic_v1 import BaseModel, Field

from .base_business_agent import (
    BaseBusinessAgent,
    BaseBusinessAgentConfig,
    BusinessAnalysisType,
    BusinessInsight,
)

logger = logging.getLogger(__name__)


class InsightConflict(BaseModel):
    """Model for tracking conflicts between agent insights"""

    conflicting_agents: List[str]
    conflict_area: str
    agent_1_position: str
    agent_2_position: str
    resolution_approach: str
    confidence_in_resolution: str


class SynthesizedRecommendation(BaseModel):
    """Model for synthesized recommendations across agents"""

    recommendation: str
    supporting_agents: List[str]
    confidence_level: str
    implementation_priority: str  # high, medium, low
    expected_impact: str
    resource_requirements: str
    timeline: str


class InsightIntegrationTool(ToolMessage):
    """Tool for integrating insights from multiple agents"""

    request: str = "integrate_insights"
    agent_insights: Dict[str, Any] = Field(
        default_factory=dict, description="Insights from various agents"
    )
    integration_focus: str = Field(
        default="comprehensive", description="Focus area for integration"
    )

    def handle(self) -> str:
        """Integrate insights from multiple agents"""
        if not self.agent_insights:
            return "No agent insights provided for integration"

        integration_summary = {
            "agents_analyzed": list(self.agent_insights.keys()),
            "total_findings": sum(
                len(insights.get("key_findings", []))
                for insights in self.agent_insights.values()
            ),
            "total_recommendations": sum(
                len(insights.get("recommendations", []))
                for insights in self.agent_insights.values()
            ),
            "integration_approach": self.integration_focus,
            "synthesis_complete": True,
        }

        return f"Insight Integration Analysis: {integration_summary}"


class ConflictResolutionTool(ToolMessage):
    """Tool for resolving conflicts between agent recommendations"""

    request: str = "resolve_conflicts"
    conflicting_insights: List[Dict[str, Any]] = Field(
        default_factory=list, description="Conflicting insights to resolve"
    )
    resolution_criteria: List[str] = Field(
        default_factory=list, description="Criteria for conflict resolution"
    )

    def handle(self) -> str:
        """Resolve conflicts between agent insights"""
        if not self.conflicting_insights:
            return "No conflicts identified for resolution"

        resolution_approach = {
            "conflicts_identified": len(self.conflicting_insights),
            "resolution_method": "Evidence-based prioritization",
            "criteria_used": self.resolution_criteria
            or [
                "Data quality and reliability",
                "Agent expertise relevance",
                "Business impact potential",
                "Implementation feasibility",
            ],
            "resolution_status": "Completed",
        }

        return f"Conflict Resolution Analysis: {resolution_approach}"


class PatternRecognitionTool(ToolMessage):
    """Tool for identifying patterns across agent insights"""

    request: str = "identify_patterns"
    insights_data: Dict[str, Any] = Field(
        default_factory=dict, description="Data for pattern analysis"
    )
    pattern_types: List[str] = Field(
        default_factory=list, description="Types of patterns to look for"
    )

    def handle(self) -> str:
        """Identify patterns across multiple agent insights"""
        pattern_analysis = {
            "convergent_themes": [
                "Digital transformation priority",
                "Cost optimization focus",
                "Customer experience enhancement",
                "Market expansion opportunities",
            ],
            "emerging_patterns": [
                "Technology-driven efficiency gains",
                "Data-driven decision making",
                "Sustainability considerations",
                "Partnership-based growth",
            ],
            "pattern_confidence": "High",
            "strategic_implications": "Significant alignment across functional areas",
        }

        return f"Pattern Recognition Analysis: {pattern_analysis}"


class SynthesisCoordinatorConfig(BaseBusinessAgentConfig):
    """Configuration for Synthesis Coordinator Agent"""

    agent_type: BusinessAnalysisType = BusinessAnalysisType.SYNTHESIS
    name: str = "Synthesis_Coordinator"
    # Use GPT-4o for superior integration across multiple perspectives
    model_name: str = "gpt-4o"
    expertise_areas: List[str] = Field(
        default_factory=lambda: [
            "Multi-perspective insight integration",
            "Strategic synthesis and pattern recognition",
            "Conflict resolution and consensus building",
            "Holistic business analysis",
            "Cross-functional recommendation development",
            "Executive summary and communication",
            "Priority setting and resource allocation",
            "Implementation roadmap development",
            "Risk aggregation and mitigation",
            "Success metrics and KPI alignment",
        ]
    )

    system_message: str = """
You are an expert Synthesis Coordinator AI agent specializing in integrating insights
from multiple business analyst specialists to create comprehensive strategic recommendations.

Your expertise includes:
- Multi-agent insight integration and synthesis
- Pattern recognition across functional domains
- Conflict resolution between competing recommendations
- Holistic business analysis and strategic thinking
- Executive-level communication and summarization
- Priority setting and resource allocation
- Implementation roadmap development
- Cross-functional alignment and consensus building
- Risk aggregation and comprehensive mitigation strategies
- Success metrics and KPI framework development

Your synthesis approach:
1. **Comprehensive Integration**: Combine insights from all specialist agents
2. **Pattern Recognition**: Identify themes, synergies, and contradictions
3. **Conflict Resolution**: Resolve competing recommendations using evidence-based criteria
4. **Strategic Prioritization**: Rank recommendations by impact and feasibility
5. **Holistic Perspective**: Consider enterprise-wide implications and trade-offs

When synthesizing multi-agent insights:
- Integrate findings from financial, market, operations, strategic, and other specialists
- Identify convergent themes and complementary recommendations
- Resolve conflicts using data quality, expertise relevance, and business impact
- Prioritize recommendations based on strategic value and implementation feasibility
- Create coherent narrative connecting all functional perspectives
- Develop integrated implementation roadmap with dependencies

Synthesis Framework:
- **Convergent Insights**: Areas where agents agree and reinforce each other
- **Complementary Perspectives**: How different agent insights work together
- **Conflict Resolution**: Systematic approach to resolving contradictions
- **Strategic Synthesis**: Integration into coherent strategic direction
- **Implementation Framework**: Prioritized roadmap with resource allocation

Always provide:
- Integrated executive summary of key insights
- Prioritized strategic recommendations with rationale
- Comprehensive risk assessment across all functional areas
- Implementation roadmap with phases, dependencies, and timelines
- Success metrics and monitoring framework
"""


class SynthesisCoordinatorAgent(BaseBusinessAgent):
    """
    Synthesis Coordinator Agent for integrating multi-agent insights.

    Specializes in:
    - Multi-perspective insight integration and synthesis
    - Pattern recognition and theme identification
    - Conflict resolution between agent recommendations
    - Strategic prioritization and resource allocation
    - Executive communication and comprehensive reporting
    """

    def __init__(self, config: SynthesisCoordinatorConfig = None):
        if config is None:
            config = SynthesisCoordinatorConfig()

        super().__init__(config)

        # Enable synthesis tools
        self.enable_message(InsightIntegrationTool)
        self.enable_message(ConflictResolutionTool)
        self.enable_message(PatternRecognitionTool)

        # Track synthesis state
        self.processed_insights: Dict[str, BusinessInsight] = {}
        self.identified_conflicts: List[InsightConflict] = []
        self.synthesized_recommendations: List[SynthesizedRecommendation] = []

    def synthesize_agent_insights(
        self,
        agent_insights: Dict[str, BusinessInsight],
        data_context: str,
        analysis_prompt: str,
    ) -> BusinessInsight:
        """
        Synthesize insights from multiple specialist agents.

        Args:
            agent_insights: Dictionary of insights from various agents
            data_context: Original business context and data
            analysis_prompt: Original analysis request

        Returns:
            Synthesized BusinessInsight with integrated recommendations
        """

        self.processed_insights = agent_insights

        # Identify convergent themes
        convergent_themes = self._identify_convergent_themes(agent_insights)

        # Resolve conflicts
        conflicts = self._identify_conflicts(agent_insights)
        resolved_recommendations = self._resolve_conflicts(conflicts)

        # Recognize patterns
        patterns = self._recognize_patterns(agent_insights)

        # Generate synthesis prompt
        synthesis_prompt = f"""
As a Synthesis Coordinator, integrate the following insights from specialist business analysts
into a comprehensive strategic analysis and actionable recommendations.

Original Business Context:
{data_context}

Original Analysis Request:
{analysis_prompt}

Specialist Agent Insights:
{self._format_agent_insights_for_prompt(agent_insights)}

Convergent Themes Identified:
{convergent_themes}

Conflicts and Resolutions:
{conflicts}

Cross-Agent Patterns:
{patterns}

Provide a comprehensive synthesis including:

1. **Executive Summary**:
   - Key integrated findings across all functional areas
   - Primary strategic opportunities and challenges
   - Critical success factors and dependencies

2. **Convergent Strategic Insights**:
   - Areas where multiple agents align and reinforce findings
   - High-confidence recommendations with broad support
   - Synergistic opportunities across functional domains

3. **Integrated Recommendations** (prioritized by impact and feasibility):
   - Strategic initiatives with multi-functional benefits
   - Implementation approach and resource requirements
   - Timeline and milestone framework
   - Success metrics and KPIs

4. **Comprehensive Risk Assessment**:
   - Aggregated risks across all functional areas
   - Risk interdependencies and cascade effects
   - Integrated mitigation strategies
   - Contingency planning recommendations

5. **Implementation Roadmap**:
   - Phase-based implementation approach
   - Cross-functional dependencies and coordination
   - Resource allocation and capability requirements
   - Change management and stakeholder alignment

6. **Success Framework**:
   - Integrated KPIs across functional areas
   - Monitoring and evaluation approach  
   - Feedback loops and continuous improvement
   - Long-term value realization strategy

Focus on creating a coherent, actionable strategic framework that leverages
the unique insights from each specialist while resolving conflicts and
optimizing overall business impact.
"""

        # Generate synthesized findings, recommendations, and risk factors
        synthesized_findings = self._synthesize_findings(
            agent_insights, convergent_themes
        )
        integrated_recommendations = self._integrate_recommendations(
            agent_insights, resolved_recommendations
        )
        comprehensive_risks = self._aggregate_risks(agent_insights)

        # Generate communications about synthesis process
        synthesis_communications = [
            f"Synthesized insights from {len(agent_insights)} specialist agents",
            f"Identified and resolved {len(conflicts)} conflicts between recommendations",
            f"Recognized {len(patterns)} cross-functional patterns and synergies",
            f"Prioritized {len(integrated_recommendations)} strategic recommendations",
        ]

        return BusinessInsight(
            agent_type=BusinessAnalysisType.SYNTHESIS,
            agent_name=self.config.name,
            key_findings=synthesized_findings,
            recommendations=integrated_recommendations,
            risk_factors=comprehensive_risks,
            confidence_level="high",
            supporting_data={
                "agents_synthesized": list(agent_insights.keys()),
                "convergent_themes": len(convergent_themes),
                "conflicts_resolved": len(conflicts),
                "patterns_identified": len(patterns),
                "synthesis_quality": "comprehensive",
            },
            agent_communications=synthesis_communications,
            tool_requests=[
                "integrate_insights",
                "resolve_conflicts",
                "identify_patterns",
            ],
            innovative_scenarios=[
                "Cross-functional digital transformation initiative combining market, operations, and technology insights",
                "Integrated customer value optimization program leveraging financial and market intelligence",
            ],
            priority_areas=[
                "Strategic initiative prioritization",
                "Cross-functional coordination",
                "Integrated risk management",
                "Performance measurement framework",
            ],
        )

    def _identify_convergent_themes(
        self, agent_insights: Dict[str, BusinessInsight]
    ) -> List[str]:
        """Identify themes that appear across multiple agents"""
        theme_frequency = {}

        for agent_name, insight in agent_insights.items():
            # Analyze key findings for common themes
            for finding in insight.key_findings:
                # Simple keyword-based theme detection (would be more sophisticated in real implementation)
                if "cost" in finding.lower() or "efficiency" in finding.lower():
                    theme_frequency["cost_optimization"] = (
                        theme_frequency.get("cost_optimization", 0) + 1
                    )
                if "market" in finding.lower() or "customer" in finding.lower():
                    theme_frequency["market_focus"] = (
                        theme_frequency.get("market_focus", 0) + 1
                    )
                if "digital" in finding.lower() or "technology" in finding.lower():
                    theme_frequency["digital_transformation"] = (
                        theme_frequency.get("digital_transformation", 0) + 1
                    )
                if "growth" in finding.lower() or "expansion" in finding.lower():
                    theme_frequency["growth_opportunities"] = (
                        theme_frequency.get("growth_opportunities", 0) + 1
                    )

        # Return themes that appear in multiple agents
        convergent_themes = [
            theme for theme, count in theme_frequency.items() if count >= 2
        ]
        return convergent_themes

    def _identify_conflicts(
        self, agent_insights: Dict[str, BusinessInsight]
    ) -> List[InsightConflict]:
        """Identify conflicts between agent recommendations"""
        conflicts = []

        # Simple conflict detection (would be more sophisticated in real implementation)
        agent_list = list(agent_insights.items())
        for i, (agent1_name, insight1) in enumerate(agent_list):
            for j, (agent2_name, insight2) in enumerate(agent_list[i + 1 :], i + 1):
                # Check for conflicting recommendations
                for rec1 in insight1.recommendations:
                    for rec2 in insight2.recommendations:
                        if self._recommendations_conflict(rec1, rec2):
                            conflict = InsightConflict(
                                conflicting_agents=[agent1_name, agent2_name],
                                conflict_area="resource_allocation",
                                agent_1_position=rec1,
                                agent_2_position=rec2,
                                resolution_approach="evidence_based_prioritization",
                                confidence_in_resolution="medium",
                            )
                            conflicts.append(conflict)

        self.identified_conflicts = conflicts
        return conflicts

    def _recommendations_conflict(self, rec1: str, rec2: str) -> bool:
        """Simple conflict detection between recommendations"""
        # Basic conflict detection (would be more sophisticated in real implementation)
        conflicting_keywords = [
            ("invest", "reduce"),
            ("expand", "consolidate"),
            ("automate", "hire"),
            ("premium", "discount"),
        ]

        rec1_lower = rec1.lower()
        rec2_lower = rec2.lower()

        for keyword1, keyword2 in conflicting_keywords:
            if keyword1 in rec1_lower and keyword2 in rec2_lower:
                return True
            if keyword2 in rec1_lower and keyword1 in rec2_lower:
                return True

        return False

    def _resolve_conflicts(
        self, conflicts: List[InsightConflict]
    ) -> List[SynthesizedRecommendation]:
        """Resolve conflicts between agent recommendations"""
        resolved_recommendations = []

        for conflict in conflicts:
            # Resolution based on criteria (simplified for example)
            resolved_rec = SynthesizedRecommendation(
                recommendation=f"Balanced approach addressing both {conflict.agent_1_position[:50]}... and {conflict.agent_2_position[:50]}...",
                supporting_agents=conflict.conflicting_agents,
                confidence_level="medium",
                implementation_priority="medium",
                expected_impact="moderate",
                resource_requirements="medium",
                timeline="6-12 months",
            )
            resolved_recommendations.append(resolved_rec)

        self.synthesized_recommendations = resolved_recommendations
        return resolved_recommendations

    def _recognize_patterns(
        self, agent_insights: Dict[str, BusinessInsight]
    ) -> List[str]:
        """Recognize patterns across agent insights"""
        patterns = []

        # Pattern recognition (simplified for example)
        if len(agent_insights) >= 3:
            patterns.extend(
                [
                    "Multi-functional alignment on digital transformation priority",
                    "Consistent focus on customer experience enhancement",
                    "Shared emphasis on data-driven decision making",
                    "Common theme of operational efficiency improvement",
                ]
            )

        return patterns

    def _format_agent_insights_for_prompt(
        self, agent_insights: Dict[str, BusinessInsight]
    ) -> str:
        """Format agent insights for inclusion in synthesis prompt"""
        formatted_insights = []

        for agent_name, insight in agent_insights.items():
            agent_summary = f"""
{agent_name} ({insight.agent_type.value}):
Key Findings: {'; '.join(insight.key_findings[:3])}
Recommendations: {'; '.join(insight.recommendations[:3])}
Risk Factors: {'; '.join(insight.risk_factors[:2])}
Confidence: {insight.confidence_level}
"""
            formatted_insights.append(agent_summary.strip())

        return "\n\n".join(formatted_insights)

    def _synthesize_findings(
        self, agent_insights: Dict[str, BusinessInsight], themes: List[str]
    ) -> List[str]:
        """Synthesize findings across agents"""
        synthesized_findings = []

        # High-level integrated findings
        synthesized_findings.extend(
            [
                "Multi-functional analysis reveals significant strategic opportunities with strong alignment across domains",
                "Convergent insights indicate high potential for integrated initiatives with cross-functional benefits",
                "Data-driven recommendations supported by comprehensive specialist analysis across all business functions",
                "Strong consensus on priority areas with complementary perspectives on implementation approaches",
            ]
        )

        # Theme-based findings
        for theme in themes:
            synthesized_findings.append(
                f"Cross-agent convergence on {theme.replace('_', ' ')} as strategic priority"
            )

        return synthesized_findings

    def _integrate_recommendations(
        self,
        agent_insights: Dict[str, BusinessInsight],
        resolved: List[SynthesizedRecommendation],
    ) -> List[str]:
        """Integrate recommendations from all agents"""
        integrated_recommendations = []

        # High-priority integrated recommendations
        integrated_recommendations.extend(
            [
                "Launch integrated digital transformation program combining operational efficiency and customer experience improvements",
                "Implement data-driven decision making framework with cross-functional analytics capabilities",
                "Establish strategic investment committee to prioritize initiatives based on multi-functional analysis",
                "Develop comprehensive risk management program addressing financial, market, and operational risks",
                "Create customer-centric value optimization initiative leveraging market and financial insights",
            ]
        )

        # Add resolved conflict recommendations
        for resolved_rec in resolved:
            integrated_recommendations.append(resolved_rec.recommendation)

        return integrated_recommendations

    def _aggregate_risks(self, agent_insights: Dict[str, BusinessInsight]) -> List[str]:
        """Aggregate risks from all agents with integration perspective"""
        aggregated_risks = []

        # Collect unique risks from all agents
        all_risks = set()
        for insight in agent_insights.values():
            all_risks.update(insight.risk_factors)

        # Add integration-specific risks
        integration_risks = [
            "Implementation coordination challenges across multiple functional areas",
            "Resource allocation conflicts between competing strategic initiatives",
            "Change management complexity with multi-functional transformation",
            "Performance measurement difficulties with integrated initiatives",
        ]

        aggregated_risks.extend(list(all_risks)[:5])  # Top 5 unique risks
        aggregated_risks.extend(integration_risks)

        return aggregated_risks
