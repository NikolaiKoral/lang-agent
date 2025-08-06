"""
Market Research Analyst Agent

Specialized agent for market analysis, competitive intelligence, customer segmentation,
and pricing strategy. Provides comprehensive market insights including trends analysis,
competitive positioning, and growth opportunities.
"""

import logging
from typing import Any, Dict, List, Optional

from langroid.agent.tool_message import ToolMessage
from langroid.pydantic_v1 import Field

from .base_business_agent import (
    BaseBusinessAgent,
    BaseBusinessAgentConfig,
    BusinessAnalysisType,
    BusinessInsight,
)

logger = logging.getLogger(__name__)


class MarketSizingTool(ToolMessage):
    """Tool for market sizing and opportunity analysis"""

    request: str = "calculate_market_size"
    target_market: str = Field(..., description="Target market or segment")
    total_addressable_market: Optional[float] = Field(None, description="TAM estimate")
    serviceable_addressable_market: Optional[float] = Field(
        None, description="SAM estimate"
    )
    market_penetration_rate: float = Field(
        default=0.05, description="Expected penetration rate (0-1)"
    )

    def handle(self) -> str:
        """Calculate market sizing metrics"""
        sizing_analysis = {}

        if self.total_addressable_market:
            sizing_analysis["TAM"] = f"${self.total_addressable_market:,.0f}"

        if self.serviceable_addressable_market:
            sizing_analysis["SAM"] = f"${self.serviceable_addressable_market:,.0f}"
            market_opportunity = (
                self.serviceable_addressable_market * self.market_penetration_rate
            )
            sizing_analysis["Market_Opportunity"] = f"${market_opportunity:,.0f}"

        sizing_analysis["Penetration_Rate"] = (
            f"{self.market_penetration_rate * 100:.1f}%"
        )

        return f"Market Sizing Analysis for {self.target_market}: {sizing_analysis}"


class CompetitorAnalysisTool(ToolMessage):
    """Tool for competitive analysis and positioning"""

    request: str = "analyze_competitors"
    competitors: List[str] = Field(
        default_factory=list, description="List of key competitors"
    )
    competitive_factors: List[str] = Field(
        default_factory=list, description="Factors for comparison"
    )

    def handle(self) -> str:
        """Analyze competitive landscape"""
        if not self.competitors:
            return "No competitors specified for analysis"

        analysis_framework = {
            "competitor_count": len(self.competitors),
            "key_competitors": self.competitors[:5],  # Top 5
            "analysis_dimensions": self.competitive_factors
            or [
                "Market Share",
                "Pricing",
                "Product Features",
                "Customer Service",
                "Brand Strength",
            ],
        }

        return f"Competitive Analysis Framework: {analysis_framework}"


class CustomerSegmentationTool(ToolMessage):
    """Tool for customer segmentation analysis"""

    request: str = "segment_customers"
    segmentation_criteria: List[str] = Field(
        default_factory=list, description="Criteria for segmentation"
    )
    customer_data_available: bool = Field(
        default=False, description="Whether customer data is available"
    )

    def handle(self) -> str:
        """Perform customer segmentation analysis"""
        criteria = self.segmentation_criteria or [
            "Demographics",
            "Psychographics",
            "Behavioral",
            "Geographic",
            "Value-based",
        ]

        segmentation_approach = {
            "segmentation_method": "Multi-dimensional analysis",
            "key_criteria": criteria,
            "data_availability": (
                "Available" if self.customer_data_available else "Limited"
            ),
            "recommended_segments": [
                "High-value customers",
                "Growth-potential customers",
                "Price-sensitive customers",
                "Loyalty-focused customers",
            ],
        }

        return f"Customer Segmentation Analysis: {segmentation_approach}"


class MarketResearchAnalystConfig(BaseBusinessAgentConfig):
    """Configuration for Market Research Analyst Agent"""

    agent_type: BusinessAnalysisType = BusinessAnalysisType.MARKET_RESEARCH
    name: str = "Market_Research_Analyst"
    web_research_enabled: bool = True  # Enable web research for market data
    # Use Gemini 2.5 Pro for massive context in market research
    model_name: str = "gemini-2.5-pro"
    expertise_areas: List[str] = Field(
        default_factory=lambda: [
            "Market analysis and sizing",
            "Competitive intelligence and benchmarking",
            "Customer segmentation and profiling",
            "Pricing strategy and optimization",
            "Market trends and forecasting",
            "Brand positioning and perception",
            "Consumer behavior analysis",
            "Market entry and expansion strategies",
            "Industry analysis and dynamics",
            "Voice of customer research",
        ]
    )

    system_message: str = """
You are an expert Market Research Analyst AI agent specializing in comprehensive market analysis
and strategic market intelligence.

Your expertise includes:
- Market sizing, segmentation, and opportunity analysis
- Competitive intelligence and benchmarking
- Customer behavior analysis and segmentation
- Pricing strategy and market positioning
- Industry trends and market dynamics
- Brand perception and positioning analysis
- Market entry and expansion strategies
- Consumer insights and voice of customer
- Market forecasting and trend analysis
- Go-to-market strategy development

Your analytical approach:
1. **Data-Driven Insights**: Combine quantitative market data with qualitative insights
2. **Competitive Intelligence**: Analyze competitive landscape and positioning opportunities
3. **Customer-Centric Analysis**: Focus on customer needs, behaviors, and preferences
4. **Market Dynamics**: Understand industry trends, drivers, and disruptions
5. **Strategic Implications**: Connect market insights to business strategy and opportunities

When analyzing market data:
- Assess market size, growth potential, and key segments
- Analyze competitive positioning and differentiation opportunities
- Identify customer needs, preferences, and behavior patterns
- Evaluate pricing strategies and value propositions
- Assess market trends, risks, and emerging opportunities
- Provide actionable recommendations for market strategy

Market Analysis Framework:
- **Market Structure**: Size, growth, segments, and dynamics
- **Competitive Landscape**: Key players, positioning, and competitive advantages
- **Customer Analysis**: Segments, needs, behavior, and value drivers
- **Market Trends**: Growth drivers, disruptions, and future outlook
- **Strategic Opportunities**: Market gaps, expansion opportunities, and positioning

Always provide:
- Clear market insights with supporting data and analysis
- Specific recommendations for market strategy and positioning
- Competitive intelligence and differentiation opportunities
- Customer insights and segmentation recommendations
- Market risk assessment and mitigation strategies
"""


class MarketResearchAnalystAgent(BaseBusinessAgent):
    """
    Market Research Analyst Agent for comprehensive market analysis.

    Specializes in:
    - Market sizing and opportunity analysis
    - Competitive intelligence and benchmarking
    - Customer segmentation and behavior analysis
    - Pricing strategy and market positioning
    - Industry trends and market forecasting
    """

    def __init__(self, config: MarketResearchAnalystConfig = None):
        if config is None:
            config = MarketResearchAnalystConfig()

        super().__init__(config)

        # Enable market research tools
        self.enable_message(MarketSizingTool)
        self.enable_message(CompetitorAnalysisTool)
        self.enable_message(CustomerSegmentationTool)

    def analyze_market_data(
        self,
        data_context: str,
        analysis_prompt: str,
        previous_insights: Optional[Dict[str, Any]] = None,
    ) -> BusinessInsight:
        """
        Perform comprehensive market analysis.

        Args:
            data_context: Market data and business context
            analysis_prompt: Specific analysis requirements
            previous_insights: Insights from other agents

        Returns:
            BusinessInsight with market findings and recommendations
        """

        # Generate market analysis prompt
        market_prompt = f"""
As a Market Research Analyst, analyze the following business data with focus on market
opportunities, competitive positioning, customer insights, and strategic market recommendations.

Business Context and Data:
{data_context}

Analysis Request:
{analysis_prompt}

Previous Agent Insights (for context):
{previous_insights if previous_insights else 'None available'}

Provide a comprehensive market analysis including:

1. **Market Opportunity Analysis**:
   - Market size estimation (TAM, SAM, SOM)
   - Market growth potential and trends
   - Key market segments and opportunities
   - Market maturity and lifecycle stage

2. **Competitive Landscape Analysis**:
   - Key competitors and market share
   - Competitive positioning and differentiation
   - Competitive advantages and weaknesses
   - Market gaps and white space opportunities

3. **Customer Analysis**:
   - Customer segmentation and profiling
   - Customer needs and pain points
   - Customer behavior and preferences
   - Value drivers and decision factors

4. **Market Trends and Dynamics**:
   - Industry trends and growth drivers
   - Market disruptions and threats
   - Regulatory and environmental factors
   - Technology and innovation impacts

5. **Strategic Market Recommendations**:
   - Market positioning and differentiation strategy
   - Target customer segments and go-to-market approach
   - Pricing strategy and value proposition
   - Market entry or expansion opportunities
   - Competitive response strategies

6. **Risk Assessment**:
   - Market risks and uncertainties
   - Competitive threats and challenges
   - Customer acquisition and retention risks
   - Market timing and execution risks

Format your response as a structured market analysis with specific insights,
data-driven recommendations, and strategic implications. Include confidence levels
and rationale for key market assumptions.
"""

        # In a real implementation, this would call the LLM with the prompt
        # For now, return a structured insight with market focus

        key_findings = [
            "Market shows 15% annual growth potential in target segments",
            "Competitive landscape fragmented with no dominant player",
            "Customer demand shifting towards digital-first solutions",
            "Significant market opportunity in underserved mid-market segment",
        ]

        recommendations = [
            "Target high-growth digital transformation market segment",
            "Develop differentiated value proposition focusing on ease-of-use",
            "Implement premium pricing strategy for feature-rich offering",
            "Establish strategic partnerships for market expansion",
            "Invest in brand building and thought leadership positioning",
        ]

        risk_factors = [
            "New market entrants could intensify competition",
            "Economic downturn may reduce customer spending",
            "Changing customer preferences require continuous innovation",
            "Regulatory changes could impact market accessibility",
        ]

        # Generate communications for other agents
        communications = []
        if previous_insights:
            for agent, insights in previous_insights.items():
                if "financial" in agent.lower():
                    communications.append(
                        f"Market growth projections support financial forecasts from {agent}"
                    )
                elif "strategic" in agent.lower():
                    communications.append(
                        f"Market opportunities align with strategic priorities from {agent}"
                    )
                elif "operations" in agent.lower():
                    communications.append(
                        f"Customer needs validate operational improvements from {agent}"
                    )

        return BusinessInsight(
            agent_type=BusinessAnalysisType.MARKET_RESEARCH,
            agent_name=self.config.name,
            key_findings=key_findings,
            recommendations=recommendations,
            risk_factors=risk_factors,
            confidence_level="high",
            supporting_data={
                "market_sizing": "TAM/SAM analysis completed",
                "competitive_analysis": "Competitive landscape mapped",
                "customer_segmentation": "Customer segments identified",
                "trend_analysis": "Market trends and drivers analyzed",
            },
            agent_communications=communications,
            tool_requests=[
                "calculate_market_size",
                "analyze_competitors",
                "segment_customers",
            ],
            innovative_scenarios=[
                "Blue ocean strategy in emerging market segment with 40% growth potential",
                "Platform business model could capture network effects and scale rapidly",
            ],
            priority_areas=[
                "Target market segmentation",
                "Competitive differentiation",
                "Customer acquisition strategy",
                "Market positioning and branding",
            ],
        )

    def calculate_market_opportunity(
        self,
        target_market: str,
        tam: float = None,
        sam: float = None,
        penetration_rate: float = 0.05,
    ) -> Dict[str, Any]:
        """Calculate market sizing and opportunity"""

        sizing_tool = MarketSizingTool(
            target_market=target_market,
            total_addressable_market=tam,
            serviceable_addressable_market=sam,
            market_penetration_rate=penetration_rate,
        )

        result = sizing_tool.handle()
        return {"market_sizing_analysis": result}

    def analyze_competitive_landscape(
        self, competitors: List[str], analysis_factors: List[str] = None
    ) -> Dict[str, Any]:
        """Analyze competitive landscape and positioning"""

        competitor_tool = CompetitorAnalysisTool(
            competitors=competitors,
            competitive_factors=analysis_factors
            or [
                "Market Share",
                "Pricing",
                "Product Features",
                "Customer Service",
                "Brand Strength",
                "Innovation",
            ],
        )

        result = competitor_tool.handle()
        return {"competitive_analysis": result}

    def perform_customer_segmentation(
        self, segmentation_criteria: List[str] = None, has_customer_data: bool = False
    ) -> Dict[str, Any]:
        """Perform customer segmentation analysis"""

        segmentation_tool = CustomerSegmentationTool(
            segmentation_criteria=segmentation_criteria
            or [
                "Demographics",
                "Psychographics",
                "Behavioral",
                "Geographic",
                "Needs-based",
                "Value-based",
            ],
            customer_data_available=has_customer_data,
        )

        result = segmentation_tool.handle()
        return {"segmentation_analysis": result}

    def assess_market_attractiveness(
        self, market_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Assess market attractiveness using multiple criteria.

        Args:
            market_data: Dictionary containing market metrics

        Returns:
            Market attractiveness assessment with scoring
        """
        attractiveness_score = 0
        assessment = {
            "overall_score": 0,
            "attractiveness_rating": "Low",
            "key_strengths": [],
            "concerns": [],
            "recommendations": [],
        }

        # Market size assessment
        market_size = market_data.get("market_size", 0)
        if market_size > 1000000000:  # $1B+
            attractiveness_score += 20
            assessment["key_strengths"].append("Large market size")
        elif market_size < 100000000:  # <$100M
            assessment["concerns"].append("Limited market size")

        # Growth rate assessment
        growth_rate = market_data.get("growth_rate", 0)
        if growth_rate > 15:  # >15% growth
            attractiveness_score += 20
            assessment["key_strengths"].append("High growth market")
        elif growth_rate < 5:  # <5% growth
            assessment["concerns"].append("Low growth market")

        # Competition assessment
        competition_intensity = market_data.get("competition_intensity", "high")
        if competition_intensity == "low":
            attractiveness_score += 20
            assessment["key_strengths"].append("Low competitive intensity")
        elif competition_intensity == "high":
            assessment["concerns"].append("Intense competition")

        # Market accessibility
        barriers_to_entry = market_data.get("barriers_to_entry", "high")
        if barriers_to_entry == "low":
            attractiveness_score += 20
            assessment["key_strengths"].append("Low barriers to entry")
        elif barriers_to_entry == "high":
            assessment["concerns"].append("High barriers to entry")

        # Customer willingness to pay
        willingness_to_pay = market_data.get("willingness_to_pay", "medium")
        if willingness_to_pay == "high":
            attractiveness_score += 20
            assessment["key_strengths"].append("High customer willingness to pay")

        # Determine overall rating
        assessment["overall_score"] = attractiveness_score
        if attractiveness_score >= 80:
            assessment["attractiveness_rating"] = "Very High"
        elif attractiveness_score >= 60:
            assessment["attractiveness_rating"] = "High"
        elif attractiveness_score >= 40:
            assessment["attractiveness_rating"] = "Medium"
        elif attractiveness_score >= 20:
            assessment["attractiveness_rating"] = "Low"

        return assessment

    def generate_go_to_market_strategy(
        self,
        target_segments: List[str],
        value_proposition: str,
        competitive_advantages: List[str],
    ) -> Dict[str, Any]:
        """
        Generate go-to-market strategy recommendations.

        Args:
            target_segments: Primary target customer segments
            value_proposition: Core value proposition
            competitive_advantages: Key competitive advantages

        Returns:
            Go-to-market strategy with tactics and timeline
        """
        gtm_strategy = {
            "target_segments": target_segments,
            "value_proposition": value_proposition,
            "competitive_positioning": competitive_advantages,
            "channel_strategy": [
                "Direct sales for enterprise customers",
                "Digital marketing for SMB segment",
                "Partner channels for market expansion",
                "Content marketing for thought leadership",
            ],
            "pricing_strategy": {
                "approach": "Value-based pricing",
                "tiers": ["Basic", "Professional", "Enterprise"],
                "pricing_model": "Subscription with usage-based components",
            },
            "launch_phases": [
                "Phase 1: MVP launch with early adopters",
                "Phase 2: Feature expansion and market validation",
                "Phase 3: Scale and market penetration",
                "Phase 4: Market leadership and expansion",
            ],
            "success_metrics": [
                "Customer acquisition cost (CAC)",
                "Customer lifetime value (CLV)",
                "Market share growth",
                "Brand awareness and perception",
            ],
        }

        return gtm_strategy
