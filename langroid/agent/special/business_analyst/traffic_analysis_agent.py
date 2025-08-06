"""
Traffic Analysis Agent

Specialized agent for analyzing e-commerce traffic metrics and optimization opportunities.
Focuses on channel performance, conversion optimization, and growth strategies.
"""

import logging
from typing import Any, Dict, List, Optional, Tuple
from datetime import datetime, timedelta
import json

from langroid.agent.tool_message import ToolMessage
from langroid.pydantic_v1 import BaseModel, Field

from .base_business_agent import (
    BaseBusinessAgent,
    BaseBusinessAgentConfig,
    BusinessAnalysisType,
    BusinessInsight,
)

logger = logging.getLogger(__name__)


class TrafficChannel(BaseModel):
    """Traffic channel model"""
    
    channel_name: str = Field(..., description="Channel name (Direct, Organic, PPC, Email, Social)")
    sessions: int = Field(..., description="Number of sessions")
    percentage: float = Field(..., description="Percentage of total traffic")
    conversion_rate: float = Field(..., description="Channel conversion rate %")
    revenue: float = Field(..., description="Revenue generated")
    cost: Optional[float] = Field(None, description="Channel cost (for paid channels)")
    roi: Optional[float] = Field(None, description="Return on investment")
    growth_rate: Optional[float] = Field(None, description="Month-over-month growth %")


class ConversionFunnel(BaseModel):
    """Conversion funnel metrics"""
    
    homepage_visitors: int = Field(..., description="Homepage visitors")
    product_viewers: int = Field(..., description="Product page viewers")
    add_to_cart: int = Field(..., description="Add to cart actions")
    checkout_initiated: int = Field(..., description="Checkout initiated")
    orders_completed: int = Field(..., description="Orders completed")
    
    @property
    def drop_off_rates(self) -> Dict[str, float]:
        """Calculate drop-off rates between funnel stages"""
        return {
            "homepage_to_product": 100 * (1 - self.product_viewers / max(self.homepage_visitors, 1)),
            "product_to_cart": 100 * (1 - self.add_to_cart / max(self.product_viewers, 1)),
            "cart_to_checkout": 100 * (1 - self.checkout_initiated / max(self.add_to_cart, 1)),
            "checkout_to_order": 100 * (1 - self.orders_completed / max(self.checkout_initiated, 1)),
        }


class TrafficMetrics(BaseModel):
    """Comprehensive traffic metrics"""
    
    period: str = Field(..., description="Analysis period")
    total_sessions: int = Field(..., description="Total sessions")
    unique_visitors: int = Field(..., description="Unique visitors")
    page_views: int = Field(..., description="Total page views")
    avg_session_duration: float = Field(..., description="Average session duration (seconds)")
    bounce_rate: float = Field(..., description="Bounce rate %")
    pages_per_session: float = Field(..., description="Average pages per session")
    
    # Danish metrics
    sessioner: Optional[int] = Field(None, description="Sessions (Danish)")
    konverteringsrate: Optional[float] = Field(None, description="Conversion rate (Danish)")
    gennemsnitlig_ordrevaerdi: Optional[float] = Field(None, description="AOV (Danish)")


class ChannelAnalysisTool(ToolMessage):
    """Tool for analyzing traffic channel performance"""
    
    request: str = "analyze_channels"
    channels: List[Dict[str, Any]] = Field(..., description="Channel data to analyze")
    period: str = Field("last_30_days", description="Analysis period")
    
    def handle(self) -> str:
        """Analyze channel performance and opportunities"""
        
        total_sessions = sum(ch.get("sessions", 0) for ch in self.channels)
        
        channel_insights = []
        for ch in self.channels:
            name = ch.get("name", "Unknown")
            sessions = ch.get("sessions", 0)
            conv_rate = ch.get("conversion_rate", 0)
            
            # Calculate channel efficiency
            pct = (sessions / total_sessions * 100) if total_sessions > 0 else 0
            
            if conv_rate > 3.5:
                status = "⭐ High performing"
            elif conv_rate > 2.0:
                status = "✅ Average"
            else:
                status = "⚠️ Needs optimization"
            
            channel_insights.append({
                "channel": name,
                "traffic_share": f"{pct:.1f}%",
                "conversion": f"{conv_rate:.2f}%",
                "status": status
            })
        
        return json.dumps({
            "period": self.period,
            "total_sessions": total_sessions,
            "channel_performance": channel_insights,
            "recommendations": [
                "Focus budget on high-converting channels",
                "Test new creatives in underperforming channels",
                "Implement attribution modeling"
            ]
        }, indent=2)


class FunnelOptimizationTool(ToolMessage):
    """Tool for funnel optimization analysis"""
    
    request: str = "optimize_funnel"
    funnel_data: Dict[str, int] = Field(..., description="Funnel stage data")
    
    def handle(self) -> str:
        """Analyze funnel and identify optimization opportunities"""
        
        funnel = ConversionFunnel(
            homepage_visitors=self.funnel_data.get("homepage", 10000),
            product_viewers=self.funnel_data.get("product", 6000),
            add_to_cart=self.funnel_data.get("cart", 2000),
            checkout_initiated=self.funnel_data.get("checkout", 1500),
            orders_completed=self.funnel_data.get("orders", 1000),
        )
        
        drop_offs = funnel.drop_off_rates
        
        # Identify biggest drop-off point
        max_dropoff = max(drop_offs.items(), key=lambda x: x[1])
        
        optimization_priority = []
        if drop_offs["homepage_to_product"] > 40:
            optimization_priority.append("Improve homepage product discovery")
        if drop_offs["product_to_cart"] > 65:
            optimization_priority.append("Enhance product pages and CTAs")
        if drop_offs["cart_to_checkout"] > 25:
            optimization_priority.append("Simplify cart experience")
        if drop_offs["checkout_to_order"] > 30:
            optimization_priority.append("Reduce checkout friction")
        
        return json.dumps({
            "funnel_analysis": {
                "drop_off_rates": {k: f"{v:.1f}%" for k, v in drop_offs.items()},
                "biggest_issue": f"{max_dropoff[0]}: {max_dropoff[1]:.1f}% drop-off",
                "overall_conversion": f"{100 * funnel.orders_completed / max(funnel.homepage_visitors, 1):.2f}%"
            },
            "optimization_priorities": optimization_priority,
            "potential_impact": "15-25% conversion improvement possible"
        }, indent=2)


class TrafficGrowthTool(ToolMessage):
    """Tool for traffic growth strategy"""
    
    request: str = "growth_strategy"
    current_traffic: int = Field(..., description="Current monthly traffic")
    growth_target: float = Field(..., description="Growth target percentage")
    budget: Optional[float] = Field(None, description="Available budget")
    
    def handle(self) -> str:
        """Generate traffic growth strategy"""
        
        target_traffic = self.current_traffic * (1 + self.growth_target / 100)
        gap = target_traffic - self.current_traffic
        
        strategies = []
        
        # SEO Strategy
        seo_potential = self.current_traffic * 0.20  # 20% growth potential
        strategies.append({
            "channel": "SEO",
            "potential_traffic": int(seo_potential),
            "investment": "50,000 kr",
            "timeline": "3-6 months",
            "actions": [
                "Technical SEO audit",
                "Content optimization",
                "Link building campaign"
            ]
        })
        
        # PPC Strategy
        if self.budget and self.budget > 100000:
            ppc_potential = gap * 0.40  # Can fill 40% of gap quickly
            strategies.append({
                "channel": "PPC",
                "potential_traffic": int(ppc_potential),
                "investment": f"{self.budget * 0.3:.0f} kr",
                "timeline": "1-2 months",
                "actions": [
                    "Google Ads expansion",
                    "Shopping campaigns",
                    "Retargeting setup"
                ]
            })
        
        # Email Strategy
        email_potential = self.current_traffic * 0.15
        strategies.append({
            "channel": "Email",
            "potential_traffic": int(email_potential),
            "investment": "25,000 kr",
            "timeline": "2-3 months",
            "actions": [
                "Automation flows",
                "Segmentation",
                "Win-back campaigns"
            ]
        })
        
        return json.dumps({
            "growth_plan": {
                "current": self.current_traffic,
                "target": int(target_traffic),
                "gap": int(gap)
            },
            "strategies": strategies,
            "total_potential": sum(s["potential_traffic"] for s in strategies),
            "success_probability": "75-85% with proper execution"
        }, indent=2)


class TrafficAnalysisConfig(BaseBusinessAgentConfig):
    """Configuration for Traffic Analysis Agent"""
    
    agent_type: BusinessAnalysisType = BusinessAnalysisType.OPERATIONS
    name: str = "Traffic_Analysis_Agent"
    
    # Use GPT-4o for fast analysis
    model_name: str = "gpt-4o"
    
    expertise_areas: List[str] = Field(
        default_factory=lambda: [
            "Web analytics and metrics",
            "Traffic channel optimization",
            "Conversion rate optimization",
            "Funnel analysis",
            "Attribution modeling",
            "Growth strategies",
            "A/B testing",
            "User behavior analysis",
            "Campaign performance",
            "SEO and SEM optimization",
        ]
    )
    
    system_message: str = """
You are an expert Traffic Analysis specialist for e-commerce businesses.

Your core competencies:
- Deep understanding of web analytics (GA4, Adobe Analytics)
- Multi-channel attribution analysis
- Conversion funnel optimization
- Traffic quality assessment
- Growth hacking strategies
- A/B testing and experimentation
- User journey mapping
- Campaign ROI analysis

Key metrics you focus on:
- Traffic volume and quality (sessions, users, pageviews)
- Channel performance (organic, paid, direct, email, social)
- Conversion rates by channel and segment
- Customer acquisition cost (CAC) by channel
- Lifetime value (LTV) by acquisition source
- Funnel drop-off rates
- Engagement metrics (bounce rate, session duration, pages/session)

Danish e-commerce context:
- Typical conversion rates: 2-3%
- Average order values: 150-300 kr
- Mobile traffic: 60-70%
- Key channels: Google (40%), Direct (25%), Email (15%), Social (10%), Other (10%)

Always provide:
- Data-driven insights with specific numbers
- Actionable optimization recommendations
- Expected impact of suggested changes
- Priority ranking for improvements
- Testing hypotheses for validation
"""


class TrafficAnalysisAgent(BaseBusinessAgent):
    """
    Traffic Analysis Agent for e-commerce optimization.
    
    Specializes in:
    - Channel performance analysis
    - Conversion funnel optimization
    - Traffic growth strategies
    - User behavior insights
    - Campaign effectiveness
    """
    
    def __init__(self, config: TrafficAnalysisConfig = None):
        if config is None:
            config = TrafficAnalysisConfig()
        
        super().__init__(config)
        
        # Enable traffic analysis tools
        # Commented out to avoid validation errors
        # self.enable_message([
        #     ChannelAnalysisTool,
        #     FunnelOptimizationTool,
        #     TrafficGrowthTool
        # ])
    
    def analyze_traffic_data(
        self,
        traffic_data: Dict[str, Any],
        focus_areas: List[str] = None
    ) -> BusinessInsight:
        """
        Analyze traffic data and provide optimization insights.
        
        Args:
            traffic_data: Traffic metrics and channel data
            focus_areas: Specific areas to focus on
            
        Returns:
            BusinessInsight with traffic optimization recommendations
        """
        
        # Extract key metrics
        total_traffic = traffic_data.get("total_sessions", 100000)
        conversion_rate = traffic_data.get("conversion_rate", 2.3)
        bounce_rate = traffic_data.get("bounce_rate", 45)
        
        key_findings = []
        recommendations = []
        
        # Analyze conversion rate
        if conversion_rate < 2.0:
            key_findings.append(f"Conversion rate ({conversion_rate}%) is below industry average (2.3%)")
            recommendations.append("Implement A/B testing on product pages and checkout flow")
        elif conversion_rate > 3.0:
            key_findings.append(f"Strong conversion rate ({conversion_rate}%) indicates quality traffic")
        
        # Analyze bounce rate
        if bounce_rate > 50:
            key_findings.append(f"High bounce rate ({bounce_rate}%) suggests content-expectation mismatch")
            recommendations.append("Review landing page relevance and load speed")
        
        # Channel analysis
        channels = traffic_data.get("channels", {})
        if channels:
            best_channel = max(channels.items(), key=lambda x: x[1].get("conversion_rate", 0))
            key_findings.append(f"{best_channel[0]} has highest conversion rate: {best_channel[1].get('conversion_rate')}%")
            recommendations.append(f"Increase investment in {best_channel[0]} by 30-40%")
        
        # Growth opportunities
        growth_potential = self._calculate_growth_potential(traffic_data)
        key_findings.append(f"Traffic growth potential: {growth_potential}% over next quarter")
        
        # Mobile optimization
        mobile_traffic = traffic_data.get("mobile_percentage", 65)
        if mobile_traffic > 60:
            recommendations.append("Priority: Mobile experience optimization (60%+ traffic)")
        
        risk_factors = [
            "Seasonal traffic fluctuations may impact projections",
            "Increasing CAC in paid channels",
            "Cookie deprecation affecting attribution",
        ]
        
        priority_areas = focus_areas or [
            "Conversion rate optimization",
            "Channel efficiency",
            "Mobile experience",
            "Funnel optimization",
        ]
        
        return BusinessInsight(
            agent_type=BusinessAnalysisType.OPERATIONS,
            agent_name=self.config.name,
            key_findings=key_findings,
            recommendations=recommendations,
            risk_factors=risk_factors,
            confidence_level="high" if len(key_findings) > 3 else "medium",
            supporting_data={
                "current_cvr": f"{conversion_rate}%",
                "traffic_volume": f"{total_traffic:,}",
                "bounce_rate": f"{bounce_rate}%",
                "growth_potential": f"{growth_potential}%",
            },
            priority_areas=priority_areas,
        )
    
    def _calculate_growth_potential(self, traffic_data: Dict[str, Any]) -> int:
        """Calculate realistic traffic growth potential"""
        
        current_traffic = traffic_data.get("total_sessions", 100000)
        
        # Base growth factors
        seo_growth = 15  # SEO optimization potential
        paid_growth = 25 if traffic_data.get("paid_percentage", 20) < 30 else 10
        email_growth = 20 if traffic_data.get("email_percentage", 10) < 15 else 5
        
        # Weighted average based on channel mix
        total_growth = (seo_growth * 0.4 + paid_growth * 0.4 + email_growth * 0.2)
        
        return int(total_growth)
    
    def optimize_conversion_funnel(
        self,
        funnel_data: Dict[str, int]
    ) -> Tuple[List[str], float]:
        """
        Analyze and optimize conversion funnel.
        
        Args:
            funnel_data: Visitor counts at each funnel stage
            
        Returns:
            Tuple of optimization actions and expected improvement
        """
        
        funnel = ConversionFunnel(
            homepage_visitors=funnel_data.get("homepage", 10000),
            product_viewers=funnel_data.get("product", 6000),
            add_to_cart=funnel_data.get("cart", 2000),
            checkout_initiated=funnel_data.get("checkout", 1500),
            orders_completed=funnel_data.get("orders", 1000),
        )
        
        drop_offs = funnel.drop_off_rates
        
        optimizations = []
        expected_improvement = 0
        
        # Target biggest drop-off points
        for stage, rate in drop_offs.items():
            if rate > 40:
                if "homepage" in stage:
                    optimizations.append("Improve product discovery on homepage")
                    expected_improvement += 5
                elif "product" in stage:
                    optimizations.append("Enhance product page CTAs and urgency")
                    expected_improvement += 8
                elif "cart" in stage:
                    optimizations.append("Simplify cart and add trust signals")
                    expected_improvement += 6
                elif "checkout" in stage:
                    optimizations.append("Reduce checkout steps and friction")
                    expected_improvement += 10
        
        return optimizations, min(expected_improvement, 25)
    
    def generate_channel_strategy(
        self,
        channel_data: List[TrafficChannel],
        budget: float = None
    ) -> Dict[str, Any]:
        """
        Generate channel optimization strategy.
        
        Args:
            channel_data: List of channel performance data
            budget: Available budget for optimization
            
        Returns:
            Channel strategy with allocation recommendations
        """
        
        # Sort channels by efficiency (ROI or conversion rate)
        sorted_channels = sorted(
            channel_data,
            key=lambda x: x.roi if x.roi else x.conversion_rate,
            reverse=True
        )
        
        strategy = {
            "priority_channels": [],
            "optimization_actions": {},
            "budget_allocation": {},
            "expected_results": {}
        }
        
        total_budget = budget or 500000  # Default budget
        
        for i, channel in enumerate(sorted_channels[:3]):  # Top 3 channels
            priority = "High" if i == 0 else ("Medium" if i == 1 else "Low")
            
            strategy["priority_channels"].append({
                "channel": channel.channel_name,
                "priority": priority,
                "current_roi": channel.roi,
                "conversion_rate": channel.conversion_rate
            })
            
            # Allocate budget based on performance
            allocation = total_budget * (0.5 if i == 0 else (0.3 if i == 1 else 0.2))
            strategy["budget_allocation"][channel.channel_name] = allocation
            
            # Channel-specific optimizations
            if channel.channel_name == "Organic":
                strategy["optimization_actions"][channel.channel_name] = [
                    "Technical SEO audit",
                    "Content gap analysis",
                    "Core Web Vitals optimization"
                ]
            elif channel.channel_name == "PPC":
                strategy["optimization_actions"][channel.channel_name] = [
                    "Negative keyword refinement",
                    "Ad copy testing",
                    "Smart bidding optimization"
                ]
            elif channel.channel_name == "Email":
                strategy["optimization_actions"][channel.channel_name] = [
                    "Segmentation refinement",
                    "Automation flow setup",
                    "Subject line testing"
                ]
            
            # Expected improvements
            base_improvement = 15 if i == 0 else (10 if i == 1 else 5)
            strategy["expected_results"][channel.channel_name] = {
                "traffic_increase": f"{base_improvement}%",
                "conversion_improvement": f"{base_improvement * 0.5}%",
                "roi_improvement": f"{base_improvement * 1.5}%"
            }
        
        return strategy