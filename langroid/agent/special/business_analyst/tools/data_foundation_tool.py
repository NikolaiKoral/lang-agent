"""
Data Foundation Tool

Tool for analyzing data structure, extracting business context, and building
the foundational data understanding required for comprehensive business analysis.
"""

import json
import logging
import re
from typing import Any, Dict, List, Union

from langroid.agent.tool_message import ToolMessage
from langroid.pydantic_v1 import BaseModel, Field

logger = logging.getLogger(__name__)


class DataSummary(BaseModel):
    """Model for data summary information"""

    total_records: int
    total_columns: int
    column_types: Dict[str, str]
    key_metrics: List[str]
    business_indicators: List[str]
    data_quality_score: float
    completeness_score: float


class BusinessContext(BaseModel):
    """Model for business context extraction"""

    industry_type: str
    business_function: str
    key_processes: List[str]
    stakeholder_groups: List[str]
    performance_indicators: List[str]
    strategic_themes: List[str]


class DataFoundationTool(ToolMessage):
    """Tool for building comprehensive data foundation for business analysis"""

    request: str = "build_data_foundation"
    data_content: str = Field(..., description="Raw data content or data description")
    analysis_context: str = Field(default="", description="Additional analysis context")
    include_recommendations: bool = Field(
        default=True, description="Include data recommendations"
    )

    def handle(self) -> str:
        """Build comprehensive data foundation"""
        try:
            # Analyze data structure
            data_summary = self._analyze_data_structure(self.data_content)

            # Extract business context
            business_context = self._extract_business_context(
                self.data_content, self.analysis_context
            )

            # Assess data quality
            quality_metrics = self._assess_data_quality(self.data_content)

            # Generate recommendations
            recommendations = []
            if self.include_recommendations:
                recommendations = self._generate_data_recommendations(
                    data_summary, quality_metrics
                )

            foundation_result = {
                "data_summary": (
                    data_summary.dict()
                    if isinstance(data_summary, BaseModel)
                    else data_summary
                ),
                "business_context": (
                    business_context.dict()
                    if isinstance(business_context, BaseModel)
                    else business_context
                ),
                "quality_metrics": quality_metrics,
                "recommendations": recommendations,
                "foundation_quality": self._calculate_foundation_quality(
                    data_summary, quality_metrics
                ),
                "analysis_readiness": self._assess_analysis_readiness(
                    data_summary, quality_metrics
                ),
            }

            return (
                f"Data Foundation Analysis: {json.dumps(foundation_result, indent=2)}"
            )

        except Exception as e:
            logger.error(f"Data foundation analysis failed: {str(e)}")
            return f"Data Foundation Error: {str(e)}"

    def _analyze_data_structure(
        self, data_content: str
    ) -> Union[DataSummary, Dict[str, Any]]:
        """Analyze structure and characteristics of the data"""
        try:
            # Simple analysis based on content structure
            lines = data_content.split("\n")
            total_records = (
                len(lines) - 1 if lines else 0
            )  # Assume first line is header

            # Detect columns from first few lines
            columns = []
            column_types = {}

            if lines:
                # Try to detect CSV-like structure
                first_line = lines[0]
                if "," in first_line or "\t" in first_line or "|" in first_line:
                    delimiter = (
                        ","
                        if "," in first_line
                        else "\t" if "\t" in first_line else "|"
                    )
                    columns = [col.strip() for col in first_line.split(delimiter)]

                    # Analyze data types from second line if available
                    if len(lines) > 1:
                        data_row = lines[1].split(delimiter)
                        for i, col in enumerate(columns):
                            if i < len(data_row):
                                value = data_row[i].strip()
                                if value.replace(".", "").replace("-", "").isdigit():
                                    column_types[col] = "numeric"
                                elif value.lower() in ["true", "false", "yes", "no"]:
                                    column_types[col] = "boolean"
                                else:
                                    column_types[col] = "text"

            # Identify key metrics and business indicators
            key_metrics = self._identify_key_metrics(columns)
            business_indicators = self._identify_business_indicators(
                columns, data_content
            )

            return DataSummary(
                total_records=total_records,
                total_columns=len(columns),
                column_types=column_types,
                key_metrics=key_metrics,
                business_indicators=business_indicators,
                data_quality_score=self._calculate_data_quality_score(data_content),
                completeness_score=self._calculate_completeness_score(data_content),
            )

        except Exception as e:
            logger.error(f"Data structure analysis failed: {str(e)}")
            return {
                "error": str(e),
                "basic_analysis": {
                    "content_length": len(data_content),
                    "line_count": len(data_content.split("\n")),
                    "has_numerical_data": bool(re.search(r"\d+", data_content)),
                    "has_currency_data": bool(re.search(r"[\$€£¥]", data_content)),
                },
            }

    def _extract_business_context(
        self, data_content: str, analysis_context: str
    ) -> Union[BusinessContext, Dict[str, Any]]:
        """Extract business context from data and additional context"""
        try:
            content_lower = (data_content + " " + analysis_context).lower()

            # Industry type detection
            industry_type = "General Business"
            if any(
                term in content_lower
                for term in ["retail", "store", "customer", "sales"]
            ):
                industry_type = "Retail"
            elif any(
                term in content_lower
                for term in ["financial", "bank", "investment", "portfolio"]
            ):
                industry_type = "Financial Services"
            elif any(
                term in content_lower
                for term in ["manufacturing", "production", "supply", "inventory"]
            ):
                industry_type = "Manufacturing"
            elif any(
                term in content_lower
                for term in ["healthcare", "patient", "medical", "hospital"]
            ):
                industry_type = "Healthcare"
            elif any(
                term in content_lower
                for term in ["technology", "software", "digital", "platform"]
            ):
                industry_type = "Technology"

            # Business function detection
            business_function = "Operations"
            if any(
                term in content_lower
                for term in ["finance", "accounting", "budget", "cost"]
            ):
                business_function = "Finance"
            elif any(
                term in content_lower
                for term in ["marketing", "campaign", "promotion", "brand"]
            ):
                business_function = "Marketing"
            elif any(
                term in content_lower
                for term in ["hr", "human resources", "employee", "staff"]
            ):
                business_function = "Human Resources"
            elif any(
                term in content_lower
                for term in ["supply chain", "logistics", "procurement", "vendor"]
            ):
                business_function = "Supply Chain"

            # Key processes identification
            key_processes = []
            if "order" in content_lower:
                key_processes.append("Order Management")
            if "inventory" in content_lower:
                key_processes.append("Inventory Management")
            if "customer" in content_lower:
                key_processes.append("Customer Management")
            if "payment" in content_lower:
                key_processes.append("Payment Processing")

            # Stakeholder groups
            stakeholder_groups = ["Management", "Operations Team"]
            if "customer" in content_lower:
                stakeholder_groups.append("Customers")
            if "supplier" in content_lower or "vendor" in content_lower:
                stakeholder_groups.append("Suppliers")
            if "employee" in content_lower:
                stakeholder_groups.append("Employees")

            # Performance indicators
            performance_indicators = self._identify_performance_indicators(
                content_lower
            )

            # Strategic themes
            strategic_themes = self._identify_strategic_themes(content_lower)

            return BusinessContext(
                industry_type=industry_type,
                business_function=business_function,
                key_processes=key_processes,
                stakeholder_groups=stakeholder_groups,
                performance_indicators=performance_indicators,
                strategic_themes=strategic_themes,
            )

        except Exception as e:
            logger.error(f"Business context extraction failed: {str(e)}")
            return {
                "error": str(e),
                "basic_context": {
                    "content_indicators": self._extract_basic_indicators(data_content),
                    "analysis_scope": (
                        analysis_context[:200]
                        if analysis_context
                        else "No additional context"
                    ),
                },
            }

    def _identify_key_metrics(self, columns: List[str]) -> List[str]:
        """Identify key business metrics from column names"""
        key_metrics = []

        for col in columns:
            col_lower = col.lower()
            if any(
                term in col_lower for term in ["revenue", "sales", "income", "profit"]
            ):
                key_metrics.append("Financial Performance")
            elif any(term in col_lower for term in ["customer", "client", "user"]):
                key_metrics.append("Customer Metrics")
            elif any(term in col_lower for term in ["cost", "expense", "spend"]):
                key_metrics.append("Cost Metrics")
            elif any(term in col_lower for term in ["quantity", "volume", "count"]):
                key_metrics.append("Volume Metrics")
            elif any(term in col_lower for term in ["rate", "percentage", "ratio"]):
                key_metrics.append("Performance Ratios")

        return list(set(key_metrics))

    def _identify_business_indicators(
        self, columns: List[str], data_content: str
    ) -> List[str]:
        """Identify business indicators from data"""
        indicators = []
        content_lower = data_content.lower()

        # Growth indicators
        if any(term in content_lower for term in ["growth", "increase", "expansion"]):
            indicators.append("Growth Trends")

        # Efficiency indicators
        if any(
            term in content_lower
            for term in ["efficiency", "productivity", "utilization"]
        ):
            indicators.append("Operational Efficiency")

        # Quality indicators
        if any(term in content_lower for term in ["quality", "satisfaction", "rating"]):
            indicators.append("Quality Metrics")

        # Risk indicators
        if any(term in content_lower for term in ["risk", "failure", "loss", "error"]):
            indicators.append("Risk Factors")

        return indicators

    def _identify_performance_indicators(self, content_lower: str) -> List[str]:
        """Identify performance indicators from content"""
        indicators = []

        if any(term in content_lower for term in ["kpi", "metric", "target", "goal"]):
            indicators.append("KPI Tracking")
        if any(term in content_lower for term in ["roi", "return", "investment"]):
            indicators.append("ROI Analysis")
        if any(term in content_lower for term in ["efficiency", "productivity"]):
            indicators.append("Efficiency Metrics")
        if any(term in content_lower for term in ["satisfaction", "nps", "rating"]):
            indicators.append("Customer Satisfaction")

        return indicators

    def _identify_strategic_themes(self, content_lower: str) -> List[str]:
        """Identify strategic themes from content"""
        themes = []

        if any(
            term in content_lower for term in ["digital", "technology", "automation"]
        ):
            themes.append("Digital Transformation")
        if any(term in content_lower for term in ["growth", "expansion", "scale"]):
            themes.append("Growth Strategy")
        if any(
            term in content_lower for term in ["cost", "efficiency", "optimization"]
        ):
            themes.append("Cost Optimization")
        if any(term in content_lower for term in ["customer", "experience", "service"]):
            themes.append("Customer Experience")
        if any(term in content_lower for term in ["innovation", "new", "development"]):
            themes.append("Innovation")

        return themes

    def _assess_data_quality(self, data_content: str) -> Dict[str, Any]:
        """Assess overall data quality"""
        lines = data_content.split("\n")

        quality_metrics = {
            "completeness": self._calculate_completeness_score(data_content),
            "consistency": self._calculate_consistency_score(data_content),
            "accuracy_indicators": self._assess_accuracy_indicators(data_content),
            "timeliness": self._assess_data_timeliness(data_content),
            "relevance": self._assess_data_relevance(data_content),
            "overall_score": 0.0,
        }

        # Calculate overall score as weighted average
        weights = {
            "completeness": 0.3,
            "consistency": 0.25,
            "accuracy_indicators": 0.25,
            "timeliness": 0.1,
            "relevance": 0.1,
        }
        quality_metrics["overall_score"] = sum(
            quality_metrics[metric] * weight for metric, weight in weights.items()
        )

        return quality_metrics

    def _calculate_data_quality_score(self, data_content: str) -> float:
        """Calculate basic data quality score"""
        score = 70.0  # Base score

        # Increase score based on content characteristics
        if len(data_content) > 1000:
            score += 10.0
        if re.search(r"\d+", data_content):  # Has numerical data
            score += 10.0
        if len(data_content.split("\n")) > 10:  # Multiple records
            score += 10.0

        return min(score, 100.0)

    def _calculate_completeness_score(self, data_content: str) -> float:
        """Calculate data completeness score"""
        lines = data_content.split("\n")
        if not lines:
            return 0.0

        # Count non-empty lines
        non_empty_lines = sum(1 for line in lines if line.strip())
        completeness = (non_empty_lines / len(lines)) * 100 if lines else 0

        return min(completeness, 100.0)

    def _calculate_consistency_score(self, data_content: str) -> float:
        """Calculate data consistency score"""
        lines = data_content.split("\n")
        if len(lines) < 2:
            return 100.0  # Single line is consistent

        # Simple consistency check based on line structure
        first_line_fields = len(lines[0].split(",")) if "," in lines[0] else 1
        consistent_lines = sum(
            1 for line in lines[1:] if len(line.split(",")) == first_line_fields
        )

        consistency = (
            (consistent_lines / (len(lines) - 1)) * 100 if len(lines) > 1 else 100
        )
        return min(consistency, 100.0)

    def _assess_accuracy_indicators(self, data_content: str) -> float:
        """Assess indicators of data accuracy"""
        accuracy_score = 75.0  # Base score

        # Check for obvious data issues
        if "null" in data_content.lower() or "na" in data_content.lower():
            accuracy_score -= 10.0
        if re.search(
            r"[^\w\s\d\.,\-\$€£¥%]", data_content
        ):  # Special characters might indicate issues
            accuracy_score -= 5.0

        # Positive indicators
        if re.search(r"\d{4}-\d{2}-\d{2}", data_content):  # Date format
            accuracy_score += 5.0
        if re.search(r"[\$€£¥]\d+", data_content):  # Currency format
            accuracy_score += 5.0

        return max(accuracy_score, 0.0)

    def _assess_data_timeliness(self, data_content: str) -> float:
        """Assess data timeliness indicators"""
        timeliness_score = 80.0  # Base score assuming recent data

        # Look for date indicators
        current_year = "2024"  # Would use actual current year
        if current_year in data_content:
            timeliness_score += 10.0
        elif "2023" in data_content:
            timeliness_score += 5.0
        elif any(year in data_content for year in ["2020", "2021", "2022"]):
            timeliness_score -= 10.0

        return min(timeliness_score, 100.0)

    def _assess_data_relevance(self, data_content: str) -> float:
        """Assess data relevance for business analysis"""
        relevance_score = 70.0  # Base score

        # Increase relevance based on business-relevant content
        business_terms = [
            "revenue",
            "profit",
            "customer",
            "market",
            "cost",
            "sales",
            "performance",
        ]
        for term in business_terms:
            if term in data_content.lower():
                relevance_score += 5.0

        return min(relevance_score, 100.0)

    def _generate_data_recommendations(
        self, data_summary: Union[DataSummary, Dict], quality_metrics: Dict[str, Any]
    ) -> List[str]:
        """Generate recommendations for data improvement"""
        recommendations = []

        # Quality-based recommendations
        overall_quality = quality_metrics.get("overall_score", 0)
        if overall_quality < 70:
            recommendations.append(
                "Improve overall data quality through validation and cleansing processes"
            )

        completeness = quality_metrics.get("completeness", 0)
        if completeness < 80:
            recommendations.append(
                "Address data completeness issues by filling missing values or records"
            )

        consistency = quality_metrics.get("consistency", 0)
        if consistency < 90:
            recommendations.append(
                "Standardize data formats and structures for better consistency"
            )

        # Structure-based recommendations
        if isinstance(data_summary, DataSummary):
            if data_summary.total_records < 100:
                recommendations.append(
                    "Consider expanding dataset size for more robust analysis"
                )
            if len(data_summary.key_metrics) < 3:
                recommendations.append(
                    "Include additional key performance metrics for comprehensive analysis"
                )

        # General recommendations
        recommendations.extend(
            [
                "Implement data governance policies for ongoing quality management",
                "Establish regular data quality monitoring and reporting",
                "Consider external data sources to enrich analysis capabilities",
            ]
        )

        return recommendations

    def _calculate_foundation_quality(
        self, data_summary: Union[DataSummary, Dict], quality_metrics: Dict[str, Any]
    ) -> str:
        """Calculate overall foundation quality rating"""
        quality_score = quality_metrics.get("overall_score", 0)

        if quality_score >= 85:
            return "Excellent"
        elif quality_score >= 70:
            return "Good"
        elif quality_score >= 55:
            return "Fair"
        else:
            return "Poor"

    def _assess_analysis_readiness(
        self, data_summary: Union[DataSummary, Dict], quality_metrics: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Assess readiness for different types of analysis"""
        overall_quality = quality_metrics.get("overall_score", 0)

        readiness = {
            "financial_analysis": (
                "Ready" if overall_quality >= 70 else "Needs Improvement"
            ),
            "market_analysis": (
                "Ready" if overall_quality >= 65 else "Needs Improvement"
            ),
            "operational_analysis": (
                "Ready" if overall_quality >= 60 else "Needs Improvement"
            ),
            "strategic_analysis": (
                "Ready" if overall_quality >= 75 else "Needs Improvement"
            ),
            "overall_readiness": (
                "Ready" if overall_quality >= 70 else "Needs Improvement"
            ),
            "recommended_next_steps": self._get_readiness_recommendations(
                overall_quality
            ),
        }

        return readiness

    def _get_readiness_recommendations(self, quality_score: float) -> List[str]:
        """Get recommendations based on analysis readiness"""
        if quality_score >= 80:
            return [
                "Proceed with comprehensive multi-agent analysis",
                "Consider advanced analytical techniques",
            ]
        elif quality_score >= 60:
            return [
                "Proceed with analysis but monitor quality",
                "Consider data enhancement for critical insights",
            ]
        else:
            return [
                "Improve data quality before analysis",
                "Focus on data cleansing and validation",
                "Consider alternative data sources",
            ]

    def _extract_basic_indicators(self, data_content: str) -> List[str]:
        """Extract basic indicators from data content"""
        indicators = []
        content_lower = data_content.lower()

        if any(term in content_lower for term in ["click", "collect", "order"]):
            indicators.append("E-commerce Operations")
        if any(term in content_lower for term in ["130 kr", "price", "cost"]):
            indicators.append("Pricing Analysis")
        if any(term in content_lower for term in ["statistics", "2024", "total"]):
            indicators.append("Performance Statistics")
        if any(term in content_lower for term in ["percentage", "andel", "procent"]):
            indicators.append("Performance Ratios")

        return indicators
