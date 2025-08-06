"""
Business Context Tool

Advanced tool for extracting, analyzing, and structuring business context from
various data sources to provide enhanced context for business analysis agents.
"""

import logging
import re
from typing import Any, Dict, List, Optional

from langroid.agent.tool_message import ToolMessage
from langroid.pydantic_v1 import BaseModel, Field

logger = logging.getLogger(__name__)


class BusinessEntity(BaseModel):
    """Model for business entities identified in context"""

    entity_type: str  # company, product, market, technology, etc.
    entity_name: str
    description: str
    relevance_score: float  # 0-1 scale
    relationships: List[str] = Field(default_factory=list)


class ContextInsight(BaseModel):
    """Model for context-derived insights"""

    insight_category: str
    insight_text: str
    confidence_level: str
    supporting_evidence: List[str]
    business_impact: str


class BusinessContextTool(ToolMessage):
    """Tool for comprehensive business context extraction and analysis"""

    request: str = "extract_business_context"
    data_content: str = Field(..., description="Raw business data and text content")
    context_focus: List[str] = Field(
        default_factory=list, description="Specific context areas to focus on"
    )
    industry_context: Optional[str] = Field(
        None, description="Industry or sector context"
    )
    analysis_depth: str = Field(
        default="comprehensive", description="Level of context analysis detail"
    )

    def handle(self) -> str:
        """Extract and analyze business context from data content"""
        if not self.data_content:
            return "No data content provided for business context extraction"

        # Perform context extraction and analysis
        context_analysis = self._analyze_business_context()

        return f"Business Context Analysis: {context_analysis}"

    def _analyze_business_context(self) -> Dict[str, Any]:
        """Perform comprehensive business context analysis"""

        # Extract key business entities
        entities = self._extract_business_entities()

        # Identify business themes and topics
        themes = self._identify_business_themes()

        # Extract quantitative insights
        metrics = self._extract_business_metrics()

        # Identify stakeholders and relationships
        stakeholders = self._identify_stakeholders()

        # Determine business environment factors
        environment = self._analyze_business_environment()

        # Generate context insights
        insights = self._generate_context_insights()

        context_analysis = {
            "context_summary": self._generate_context_summary(),
            "business_entities": entities,
            "key_themes": themes,
            "business_metrics": metrics,
            "stakeholder_map": stakeholders,
            "business_environment": environment,
            "context_insights": insights,
            "context_quality": self._assess_context_quality(),
            "analysis_completeness": self._calculate_analysis_completeness(),
            "recommendations": self._generate_context_recommendations(),
        }

        return context_analysis

    def _extract_business_entities(self) -> List[Dict[str, Any]]:
        """Extract key business entities from content"""
        entities = []

        content_lower = self.data_content.lower()

        # Company/Organization entities
        company_patterns = [
            r"\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+(?:Inc|LLC|Corp|Ltd|Company)\b",
            r"\b([A-Z][A-Z0-9&]+)\b",  # Acronyms
        ]

        for pattern in company_patterns:
            matches = re.findall(pattern, self.data_content)
            for match in matches[:5]:  # Limit to top 5
                entities.append(
                    {
                        "type": "company",
                        "name": match,
                        "relevance": 0.8,
                        "context": "business entity",
                    }
                )

        # Product/Service entities
        if any(word in content_lower for word in ["product", "service", "solution"]):
            entities.append(
                {
                    "type": "offering",
                    "name": "Core Products/Services",
                    "relevance": 0.9,
                    "context": "business offering",
                }
            )

        # Market/Industry entities
        industry_keywords = ["market", "industry", "sector", "segment"]
        for keyword in industry_keywords:
            if keyword in content_lower:
                entities.append(
                    {
                        "type": "market",
                        "name": f"{keyword.title()} Context",
                        "relevance": 0.7,
                        "context": "market environment",
                    }
                )

        return entities

    def _identify_business_themes(self) -> List[Dict[str, Any]]:
        """Identify key business themes and topics"""
        themes = []

        content_lower = self.data_content.lower()

        # Financial themes
        if any(
            word in content_lower
            for word in ["revenue", "profit", "cost", "financial", "budget"]
        ):
            themes.append(
                {
                    "theme": "Financial Performance",
                    "strength": "high",
                    "keywords": ["revenue", "profit", "cost", "financial"],
                    "description": "Financial performance and economic factors",
                }
            )

        # Market themes
        if any(
            word in content_lower
            for word in ["market", "customer", "segment", "competition"]
        ):
            themes.append(
                {
                    "theme": "Market Dynamics",
                    "strength": "high",
                    "keywords": ["market", "customer", "competition"],
                    "description": "Market conditions and competitive environment",
                }
            )

        # Operations themes
        if any(
            word in content_lower
            for word in ["process", "efficiency", "operations", "supply"]
        ):
            themes.append(
                {
                    "theme": "Operational Excellence",
                    "strength": "medium",
                    "keywords": ["process", "efficiency", "operations"],
                    "description": "Operational performance and process optimization",
                }
            )

        # Technology themes
        if any(
            word in content_lower
            for word in ["technology", "digital", "innovation", "automation"]
        ):
            themes.append(
                {
                    "theme": "Technology & Innovation",
                    "strength": "medium",
                    "keywords": ["technology", "digital", "innovation"],
                    "description": "Technology adoption and innovation initiatives",
                }
            )

        # Strategic themes
        if any(
            word in content_lower
            for word in ["strategy", "growth", "expansion", "vision"]
        ):
            themes.append(
                {
                    "theme": "Strategic Direction",
                    "strength": "high",
                    "keywords": ["strategy", "growth", "vision"],
                    "description": "Strategic planning and growth initiatives",
                }
            )

        return themes

    def _extract_business_metrics(self) -> Dict[str, Any]:
        """Extract quantitative business metrics from content"""
        metrics = {
            "financial_metrics": [],
            "operational_metrics": [],
            "market_metrics": [],
            "performance_indicators": [],
        }

        # Extract percentages
        percentage_pattern = r"(\d+(?:\.\d+)?)\s*%"
        percentages = re.findall(percentage_pattern, self.data_content)
        if percentages:
            metrics["performance_indicators"].extend(
                [f"{p}% metric" for p in percentages[:5]]
            )

        # Extract currency amounts
        currency_pattern = r"[$€£¥]\s*(\d+(?:,\d{3})*(?:\.\d{2})?)"
        currency_matches = re.findall(currency_pattern, self.data_content)
        if currency_matches:
            metrics["financial_metrics"].extend(
                [f"${amount} financial figure" for amount in currency_matches[:5]]
            )

        # Extract large numbers (potential metrics)
        number_pattern = r"\b(\d{1,3}(?:,\d{3})+)\b"
        large_numbers = re.findall(number_pattern, self.data_content)
        if large_numbers:
            metrics["operational_metrics"].extend(
                [f"{num} operational metric" for num in large_numbers[:3]]
            )

        return metrics

    def _identify_stakeholders(self) -> List[Dict[str, Any]]:
        """Identify key stakeholders mentioned in content"""
        stakeholders = []

        content_lower = self.data_content.lower()

        # Customer stakeholders
        if any(
            word in content_lower for word in ["customer", "client", "user", "buyer"]
        ):
            stakeholders.append(
                {
                    "type": "external",
                    "name": "Customers/Users",
                    "importance": "high",
                    "relationship": "revenue_source",
                }
            )

        # Employee stakeholders
        if any(
            word in content_lower for word in ["employee", "staff", "team", "workforce"]
        ):
            stakeholders.append(
                {
                    "type": "internal",
                    "name": "Employees/Team",
                    "importance": "high",
                    "relationship": "operational_capability",
                }
            )

        # Investor stakeholders
        if any(
            word in content_lower
            for word in ["investor", "shareholder", "stakeholder", "board"]
        ):
            stakeholders.append(
                {
                    "type": "external",
                    "name": "Investors/Shareholders",
                    "importance": "high",
                    "relationship": "financial_support",
                }
            )

        # Supplier stakeholders
        if any(
            word in content_lower
            for word in ["supplier", "vendor", "partner", "alliance"]
        ):
            stakeholders.append(
                {
                    "type": "external",
                    "name": "Suppliers/Partners",
                    "importance": "medium",
                    "relationship": "supply_chain",
                }
            )

        # Regulatory stakeholders
        if any(
            word in content_lower
            for word in ["regulation", "compliance", "government", "regulatory"]
        ):
            stakeholders.append(
                {
                    "type": "external",
                    "name": "Regulatory Bodies",
                    "importance": "medium",
                    "relationship": "compliance_requirement",
                }
            )

        return stakeholders

    def _analyze_business_environment(self) -> Dict[str, Any]:
        """Analyze business environment factors"""
        environment = {
            "industry_context": "General Business",
            "competitive_intensity": "medium",
            "growth_stage": "mature",
            "technology_adoption": "moderate",
            "regulatory_environment": "standard",
            "market_conditions": "stable",
        }

        content_lower = self.data_content.lower()

        # Determine industry context
        if any(word in content_lower for word in ["retail", "ecommerce", "consumer"]):
            environment["industry_context"] = "Retail/Consumer"
        elif any(
            word in content_lower for word in ["technology", "software", "digital"]
        ):
            environment["industry_context"] = "Technology"
        elif any(
            word in content_lower for word in ["manufacturing", "production", "factory"]
        ):
            environment["industry_context"] = "Manufacturing"
        elif any(
            word in content_lower for word in ["financial", "banking", "investment"]
        ):
            environment["industry_context"] = "Financial Services"

        # Assess competitive intensity
        if any(
            word in content_lower
            for word in ["intense competition", "highly competitive", "price war"]
        ):
            environment["competitive_intensity"] = "high"
        elif any(
            word in content_lower for word in ["monopoly", "market leader", "dominant"]
        ):
            environment["competitive_intensity"] = "low"

        # Determine growth stage
        if any(
            word in content_lower for word in ["startup", "early stage", "emerging"]
        ):
            environment["growth_stage"] = "growth"
        elif any(
            word in content_lower for word in ["declining", "sunset", "mature market"]
        ):
            environment["growth_stage"] = "decline"

        return environment

    def _generate_context_insights(self) -> List[Dict[str, Any]]:
        """Generate insights from context analysis"""
        insights = []

        content_lower = self.data_content.lower()

        # Financial insights
        if any(word in content_lower for word in ["revenue", "growth", "profit"]):
            insights.append(
                {
                    "category": "financial",
                    "insight": "Financial performance indicators present in business context",
                    "confidence": "high",
                    "impact": "high",
                }
            )

        # Market insights
        if any(word in content_lower for word in ["market", "customer", "segment"]):
            insights.append(
                {
                    "category": "market",
                    "insight": "Market dynamics and customer factors are key business drivers",
                    "confidence": "high",
                    "impact": "high",
                }
            )

        # Operational insights
        if any(
            word in content_lower for word in ["process", "efficiency", "operations"]
        ):
            insights.append(
                {
                    "category": "operational",
                    "insight": "Operational efficiency and process optimization opportunities identified",
                    "confidence": "medium",
                    "impact": "medium",
                }
            )

        # Strategic insights
        if any(word in content_lower for word in ["strategy", "planning", "future"]):
            insights.append(
                {
                    "category": "strategic",
                    "insight": "Strategic planning and future direction considerations evident",
                    "confidence": "medium",
                    "impact": "high",
                }
            )

        # Technology insights
        if any(
            word in content_lower for word in ["technology", "digital", "automation"]
        ):
            insights.append(
                {
                    "category": "technology",
                    "insight": "Technology and digital transformation factors present",
                    "confidence": "medium",
                    "impact": "medium",
                }
            )

        return insights

    def _generate_context_summary(self) -> str:
        """Generate comprehensive context summary"""
        content_length = len(self.data_content)

        if content_length > 2000:
            summary = "Comprehensive business context with detailed information across multiple business dimensions."
        elif content_length > 1000:
            summary = "Substantial business context covering key business areas with moderate detail."
        else:
            summary = "Basic business context with limited but focused information."

        # Add industry context if available
        if self.industry_context:
            summary += f" Industry context: {self.industry_context}."

        return summary

    def _assess_context_quality(self) -> str:
        """Assess the quality of extracted business context"""
        content_length = len(self.data_content)

        # Count business-relevant keywords
        business_keywords = [
            "revenue",
            "profit",
            "cost",
            "market",
            "customer",
            "strategy",
            "growth",
            "competition",
            "process",
            "efficiency",
            "technology",
        ]

        keyword_count = sum(
            1 for keyword in business_keywords if keyword in self.data_content.lower()
        )

        if content_length > 1500 and keyword_count >= 6:
            return "high"
        elif content_length > 800 and keyword_count >= 4:
            return "medium"
        else:
            return "basic"

    def _calculate_analysis_completeness(self) -> float:
        """Calculate completeness of context analysis"""
        completeness_factors = {
            "entities_extracted": len(self._extract_business_entities()) > 0,
            "themes_identified": len(self._identify_business_themes()) > 0,
            "metrics_found": bool(
                self._extract_business_metrics()["financial_metrics"]
            ),
            "stakeholders_identified": len(self._identify_stakeholders()) > 0,
            "environment_analyzed": True,  # Always performed
            "insights_generated": len(self._generate_context_insights()) > 0,
        }

        completed_factors = sum(1 for factor in completeness_factors.values() if factor)
        total_factors = len(completeness_factors)

        return (completed_factors / total_factors) * 100

    def _generate_context_recommendations(self) -> List[str]:
        """Generate recommendations for context enhancement"""
        recommendations = []

        content_length = len(self.data_content)

        if content_length < 500:
            recommendations.append(
                "Provide more detailed business context for enhanced analysis"
            )

        if not any(
            word in self.data_content.lower()
            for word in ["financial", "revenue", "cost"]
        ):
            recommendations.append(
                "Include financial performance data for comprehensive analysis"
            )

        if not any(
            word in self.data_content.lower()
            for word in ["market", "customer", "competition"]
        ):
            recommendations.append(
                "Add market and competitive context for strategic insights"
            )

        if not any(
            word in self.data_content.lower()
            for word in ["process", "operations", "efficiency"]
        ):
            recommendations.append(
                "Include operational context for process optimization insights"
            )

        # Default recommendations
        if not recommendations:
            recommendations = [
                "Business context is comprehensive and suitable for detailed analysis",
                "Consider adding temporal context for trend analysis",
                "Include benchmarking data for comparative analysis",
            ]

        return recommendations


class IndustryContextTool(ToolMessage):
    """Tool for industry-specific context analysis and benchmarking"""

    request: str = "analyze_industry_context"
    industry_type: str = Field(..., description="Industry or sector type")
    business_data: str = Field(..., description="Business data for industry analysis")
    benchmark_focus: List[str] = Field(
        default_factory=list, description="Specific benchmarking areas"
    )

    def handle(self) -> str:
        """Analyze business context within industry-specific framework"""
        if not self.industry_type or not self.business_data:
            return (
                "Industry type and business data required for industry context analysis"
            )

        industry_analysis = {
            "industry_overview": self._get_industry_overview(),
            "industry_metrics": self._get_industry_benchmarks(),
            "competitive_landscape": self._analyze_industry_competition(),
            "growth_trends": self._identify_industry_trends(),
            "regulatory_factors": self._assess_regulatory_environment(),
            "technology_impact": self._evaluate_technology_trends(),
            "contextual_insights": self._generate_industry_insights(),
        }

        return f"Industry Context Analysis: {industry_analysis}"

    def _get_industry_overview(self) -> Dict[str, Any]:
        """Get industry overview and characteristics"""
        industry_profiles = {
            "retail": {
                "characteristics": [
                    "Customer-centric",
                    "Seasonal variations",
                    "Inventory management",
                ],
                "key_metrics": [
                    "Sales per sq ft",
                    "Inventory turnover",
                    "Customer acquisition cost",
                ],
                "typical_margins": "3-8%",
                "growth_rate": "2-5%",
            },
            "technology": {
                "characteristics": [
                    "Innovation-driven",
                    "High growth potential",
                    "Scalable business models",
                ],
                "key_metrics": [
                    "Revenue per employee",
                    "R&D spend ratio",
                    "Customer lifetime value",
                ],
                "typical_margins": "15-25%",
                "growth_rate": "10-30%",
            },
            "manufacturing": {
                "characteristics": [
                    "Capital intensive",
                    "Efficiency focus",
                    "Supply chain dependent",
                ],
                "key_metrics": ["Asset turnover", "OEE", "Cost per unit"],
                "typical_margins": "5-15%",
                "growth_rate": "1-4%",
            },
            "financial": {
                "characteristics": [
                    "Regulatory compliance",
                    "Risk management",
                    "Trust-based relationships",
                ],
                "key_metrics": ["ROE", "Cost-to-income ratio", "Net interest margin"],
                "typical_margins": "10-20%",
                "growth_rate": "3-8%",
            },
        }

        return industry_profiles.get(
            self.industry_type.lower(),
            {
                "characteristics": ["Industry-specific factors"],
                "key_metrics": ["Standard business metrics"],
                "typical_margins": "Variable",
                "growth_rate": "Industry-dependent",
            },
        )

    def _get_industry_benchmarks(self) -> Dict[str, Any]:
        """Get industry-specific benchmark metrics"""
        return {
            "financial_benchmarks": {
                "profit_margin": "Industry average: 8-12%",
                "revenue_growth": "Industry average: 5-15%",
                "asset_turnover": "Industry average: 1.2-2.0x",
            },
            "operational_benchmarks": {
                "efficiency_metrics": "Industry-specific operational metrics",
                "quality_standards": "Industry quality benchmarks",
                "productivity_measures": "Industry productivity standards",
            },
            "market_benchmarks": {
                "market_share": "Industry market share distribution",
                "customer_metrics": "Industry customer satisfaction standards",
                "competitive_position": "Industry competitive dynamics",
            },
        }

    def _analyze_industry_competition(self) -> Dict[str, Any]:
        """Analyze industry competitive landscape"""
        return {
            "competitive_structure": "Industry competitive structure analysis",
            "key_players": "Major industry competitors and market leaders",
            "competitive_factors": "Key success factors and competitive advantages",
            "barriers_to_entry": "Industry barriers to entry and competitive moats",
            "competitive_trends": "Emerging competitive trends and dynamics",
        }

    def _identify_industry_trends(self) -> List[str]:
        """Identify key industry trends and developments"""
        return [
            "Industry-specific growth trends and market dynamics",
            "Technology adoption and digital transformation trends",
            "Regulatory changes and compliance requirements",
            "Customer behavior and preference evolution",
            "Supply chain and operational efficiency trends",
        ]

    def _assess_regulatory_environment(self) -> Dict[str, Any]:
        """Assess industry regulatory environment"""
        return {
            "regulatory_framework": "Industry regulatory structure and oversight",
            "compliance_requirements": "Key compliance obligations and standards",
            "regulatory_trends": "Emerging regulatory changes and implications",
            "compliance_costs": "Typical regulatory compliance cost structure",
        }

    def _evaluate_technology_trends(self) -> Dict[str, Any]:
        """Evaluate technology trends affecting the industry"""
        return {
            "disruptive_technologies": "Technologies disrupting industry norms",
            "adoption_trends": "Technology adoption patterns in industry",
            "digital_transformation": "Digital transformation impact on industry",
            "innovation_opportunities": "Technology-driven innovation opportunities",
        }

    def _generate_industry_insights(self) -> List[str]:
        """Generate industry-specific contextual insights"""
        return [
            f"Industry context provides benchmarking framework for {self.industry_type} sector",
            "Industry-specific metrics enable more accurate performance assessment",
            "Competitive landscape analysis reveals positioning opportunities",
            "Industry trends indicate future strategic considerations",
            "Regulatory environment shapes operational and strategic constraints",
        ]
