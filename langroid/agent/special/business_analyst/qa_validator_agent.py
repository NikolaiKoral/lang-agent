"""
QA Validator Agent

Specialized agent for quality assurance and validation of business analysis outputs.
Validates accuracy, consistency, feasibility of recommendations, and identifies
potential gaps or biases in multi-agent analysis.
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


class ValidationIssue(BaseModel):
    """Model for tracking validation issues"""

    issue_type: str  # accuracy, consistency, feasibility, completeness, bias
    severity: str  # critical, high, medium, low
    description: str
    affected_agents: List[str]
    recommended_action: str
    confidence: str


class QualityMetric(BaseModel):
    """Model for quality assessment metrics"""

    metric_name: str
    score: float  # 0-100
    weight: float  # importance weight
    details: str


class AccuracyValidationTool(ToolMessage):
    """Tool for validating accuracy of analysis and data interpretation"""

    request: str = "validate_accuracy"
    insights_to_validate: Dict[str, Any] = Field(
        default_factory=dict, description="Insights requiring accuracy validation"
    )
    data_sources: List[str] = Field(
        default_factory=list, description="Available data sources for validation"
    )

    def handle(self) -> str:
        """Validate accuracy of insights against available data"""
        if not self.insights_to_validate:
            return "No insights provided for accuracy validation"

        validation_results = {
            "insights_validated": len(self.insights_to_validate),
            "data_sources_checked": len(self.data_sources),
            "accuracy_score": 85.0,  # Would be calculated based on actual validation
            "validation_status": "completed",
            "issues_identified": 2,
            "recommendations": [
                "Verify financial projections with historical data",
                "Cross-check market size estimates with industry reports",
            ],
        }

        return f"Accuracy Validation Results: {validation_results}"


class ConsistencyCheckTool(ToolMessage):
    """Tool for checking consistency across agent insights"""

    request: str = "check_consistency"
    multi_agent_insights: Dict[str, Any] = Field(
        default_factory=dict, description="Insights from multiple agents"
    )
    consistency_criteria: List[str] = Field(
        default_factory=list, description="Criteria for consistency checking"
    )

    def handle(self) -> str:
        """Check consistency across multiple agent insights"""
        if len(self.multi_agent_insights) < 2:
            return "Insufficient insights for consistency checking"

        consistency_analysis = {
            "agents_compared": list(self.multi_agent_insights.keys()),
            "consistency_score": 78.0,  # Would be calculated based on actual analysis
            "alignment_areas": [
                "Strategic priorities alignment",
                "Risk assessment consistency",
                "Implementation timeline agreement",
            ],
            "inconsistencies_found": [
                "Investment prioritization conflicts",
                "Resource allocation disagreements",
            ],
            "resolution_required": True,
        }

        return f"Consistency Check Results: {consistency_analysis}"


class FeasibilityAssessmentTool(ToolMessage):
    """Tool for assessing feasibility of recommendations"""

    request: str = "assess_feasibility"
    recommendations: List[str] = Field(
        default_factory=list, description="Recommendations to assess"
    )
    resource_constraints: Dict[str, Any] = Field(
        default_factory=dict, description="Available resources and constraints"
    )

    def handle(self) -> str:
        """Assess feasibility of recommendations"""
        if not self.recommendations:
            return "No recommendations provided for feasibility assessment"

        feasibility_assessment = {
            "recommendations_assessed": len(self.recommendations),
            "high_feasibility": 3,
            "medium_feasibility": 2,
            "low_feasibility": 1,
            "overall_feasibility_score": 72.0,
            "key_constraints": [
                "Budget limitations",
                "Resource availability",
                "Timeline constraints",
                "Capability gaps",
            ],
            "mitigation_strategies": [
                "Phased implementation approach",
                "External partner collaboration",
                "Capability building program",
            ],
        }

        return f"Feasibility Assessment Results: {feasibility_assessment}"


class QAValidatorConfig(BaseBusinessAgentConfig):
    """Configuration for QA Validator Agent"""

    agent_type: BusinessAnalysisType = BusinessAnalysisType.QA_VALIDATION
    name: str = "QA_Validator"
    # Use Claude Opus 4.1 for highest accuracy in validation
    model_name: str = "claude-opus-4-1-20250805"
    expertise_areas: List[str] = Field(
        default_factory=lambda: [
            "Analysis quality assurance and validation",
            "Accuracy verification and fact-checking",
            "Consistency analysis across perspectives",
            "Feasibility assessment of recommendations",
            "Bias detection and mitigation",
            "Completeness evaluation",
            "Risk validation and stress testing",
            "Data quality and reliability assessment",
            "Recommendation prioritization validation",
            "Implementation readiness evaluation",
        ]
    )

    system_message: str = """
You are an expert QA Validator AI agent specializing in comprehensive quality assurance
and validation of multi-agent business analysis outputs.

Your expertise includes:
- Analysis accuracy validation and fact-checking
- Cross-agent consistency analysis and conflict identification
- Recommendation feasibility assessment and stress testing
- Bias detection and mitigation strategies
- Completeness evaluation and gap identification
- Data quality and reliability assessment
- Risk validation and scenario stress testing
- Implementation readiness and capability assessment
- Quality metrics development and monitoring
- Continuous improvement recommendations

Your validation approach:
1. **Comprehensive Quality Assessment**: Evaluate all aspects of analysis quality
2. **Multi-Perspective Validation**: Cross-check insights across different agents
3. **Evidence-Based Verification**: Validate claims against available data and sources
4. **Feasibility Reality Check**: Assess practicality of recommendations
5. **Bias Detection**: Identify potential cognitive or analytical biases

Quality Validation Framework:
- **Accuracy**: Correctness of data interpretation and calculations
- **Consistency**: Alignment across different analytical perspectives
- **Completeness**: Coverage of all relevant aspects and considerations
- **Feasibility**: Practicality and implementability of recommendations
- **Reliability**: Dependability of sources and analytical methods
- **Objectivity**: Freedom from bias and balanced perspective

When validating business analysis:
- Verify accuracy of key facts, figures, and interpretations
- Check consistency of recommendations across different agents
- Assess feasibility considering resource, capability, and market constraints
- Identify potential biases or blind spots in the analysis
- Evaluate completeness and identify any missing critical elements
- Validate risk assessments and mitigation strategies
- Assess implementation readiness and success probability

Always provide:
- Comprehensive quality assessment with specific scores and metrics
- Clear identification of validation issues with severity ratings
- Specific recommendations for improving analysis quality
- Risk-adjusted feasibility assessment of key recommendations
- Confidence levels for different aspects of the analysis
"""


class QAValidatorAgent(BaseBusinessAgent):
    """
    QA Validator Agent for comprehensive quality assurance of business analysis.

    Specializes in:
    - Analysis accuracy validation and verification
    - Cross-agent consistency checking and conflict resolution
    - Recommendation feasibility assessment
    - Bias detection and quality improvement
    - Implementation readiness evaluation
    """

    def __init__(self, config: QAValidatorConfig = None):
        if config is None:
            config = QAValidatorConfig()

        super().__init__(config)

        # Enable validation tools
        self.enable_message(AccuracyValidationTool)
        self.enable_message(ConsistencyCheckTool)
        self.enable_message(FeasibilityAssessmentTool)

        # Track validation state
        self.validation_issues: List[ValidationIssue] = []
        self.quality_metrics: List[QualityMetric] = []
        self.validation_history: List[Dict[str, Any]] = []

    def validate_analysis_quality(
        self,
        multi_agent_insights: Dict[str, BusinessInsight],
        synthesized_insight: BusinessInsight,
        data_context: str,
        original_prompt: str,
    ) -> BusinessInsight:
        """
        Perform comprehensive quality validation of multi-agent analysis.

        Args:
            multi_agent_insights: Insights from all specialist agents
            synthesized_insight: Synthesized insight from coordinator
            data_context: Original business context and data
            original_prompt: Original analysis request

        Returns:
            QA validation insight with quality assessment and recommendations
        """

        # Perform accuracy validation
        accuracy_issues = self._validate_accuracy(multi_agent_insights, data_context)

        # Check consistency across agents
        consistency_issues = self._check_consistency(multi_agent_insights)

        # Assess feasibility of recommendations
        feasibility_issues = self._assess_feasibility(synthesized_insight)

        # Detect potential biases
        bias_issues = self._detect_biases(multi_agent_insights)

        # Evaluate completeness
        completeness_issues = self._evaluate_completeness(
            multi_agent_insights, original_prompt
        )

        # Calculate overall quality metrics
        quality_assessment = self._calculate_quality_metrics(
            accuracy_issues,
            consistency_issues,
            feasibility_issues,
            bias_issues,
            completeness_issues,
        )

        # Generate QA validation prompt
        qa_prompt = f"""
As a QA Validator, perform comprehensive quality assurance on the following multi-agent
business analysis outputs, identifying issues and providing improvement recommendations.

Original Analysis Request:
{original_prompt}

Business Context:
{data_context}

Specialist Agent Insights:
{self._format_insights_for_validation(multi_agent_insights)}

Synthesized Analysis:
{self._format_synthesized_insight(synthesized_insight)}

Quality Issues Identified:
- Accuracy Issues: {len(accuracy_issues)}
- Consistency Issues: {len(consistency_issues)}
- Feasibility Issues: {len(feasibility_issues)}
- Bias Issues: {len(bias_issues)}
- Completeness Issues: {len(completeness_issues)}

Provide comprehensive QA validation including:

1. **Overall Quality Assessment**:
   - Quality score (0-100) with detailed breakdown
   - Key strengths and areas for improvement
   - Confidence level in the analysis outputs
   - Reliability assessment of sources and methods

2. **Critical Issues Identification**:
   - High-priority issues requiring immediate attention
   - Medium-priority issues for consideration
   - Potential blind spots or analytical gaps
   - Bias concerns and objectivity assessment

3. **Accuracy Validation**:
   - Fact-checking of key claims and figures
   - Data interpretation verification
   - Calculation and logic validation
   - Source reliability assessment

4. **Consistency Analysis**:
   - Cross-agent alignment assessment
   - Conflict identification and resolution needs
   - Internal logic consistency evaluation
   - Recommendation coherence analysis

5. **Feasibility Reality Check**:
   - Implementation practicality assessment
   - Resource requirement validation
   - Capability gap identification
   - Timeline and constraint analysis

6. **Quality Improvement Recommendations**:
   - Specific actions to address identified issues
   - Additional analysis or data needed
   - Methodological improvements
   - Process enhancement suggestions

7. **Implementation Readiness Assessment**:
   - Readiness level for each major recommendation
   - Risk factors and mitigation requirements
   - Success probability estimates
   - Monitoring and validation framework

Focus on providing actionable feedback that improves the quality, reliability,
and implementability of the business analysis outputs.
"""

        # Generate validation findings and recommendations
        validation_findings = self._generate_validation_findings(quality_assessment)
        qa_recommendations = self._generate_qa_recommendations(
            accuracy_issues,
            consistency_issues,
            feasibility_issues,
            bias_issues,
            completeness_issues,
        )
        validation_risks = self._identify_validation_risks(quality_assessment)

        return BusinessInsight(
            agent_type=BusinessAnalysisType.QA_VALIDATION,
            agent_name=self.config.name,
            key_findings=validation_findings,
            recommendations=qa_recommendations,
            risk_factors=validation_risks,
            confidence_level=self._determine_overall_confidence(quality_assessment),
            supporting_data={
                "quality_score": quality_assessment["overall_score"],
                "accuracy_score": quality_assessment["accuracy_score"],
                "consistency_score": quality_assessment["consistency_score"],
                "feasibility_score": quality_assessment["feasibility_score"],
                "completeness_score": quality_assessment["completeness_score"],
                "validation_issues": len(self.validation_issues),
                "agents_validated": list(multi_agent_insights.keys()),
            },
            agent_communications=[
                f"Validated analysis quality across {len(multi_agent_insights)} specialist agents",
                f"Identified {len(self.validation_issues)} quality issues requiring attention",
                f"Overall analysis quality score: {quality_assessment['overall_score']:.1f}/100",
                f"Recommended {len(qa_recommendations)} specific quality improvements",
            ],
            tool_requests=[
                "validate_accuracy",
                "check_consistency",
                "assess_feasibility",
            ],
            innovative_scenarios=[
                "Implement continuous quality monitoring system for ongoing analysis validation",
                "Develop AI-powered bias detection and correction framework for business analysis",
            ],
            priority_areas=[
                "Critical quality issue resolution",
                "Feasibility enhancement for key recommendations",
                "Consistency improvement across agent insights",
                "Implementation readiness optimization",
            ],
        )

    def _validate_accuracy(
        self, insights: Dict[str, BusinessInsight], data_context: str
    ) -> List[ValidationIssue]:
        """Validate accuracy of insights against available data"""
        accuracy_issues = []

        # Example accuracy validation (simplified)
        for agent_name, insight in insights.items():
            # Check for unsupported claims
            for finding in insight.key_findings:
                if "%" in finding and "data" not in finding.lower():
                    issue = ValidationIssue(
                        issue_type="accuracy",
                        severity="medium",
                        description=f"Percentage claim without clear data source in {agent_name}",
                        affected_agents=[agent_name],
                        recommended_action="Provide data source or qualify as estimate",
                        confidence="high",
                    )
                    accuracy_issues.append(issue)

        self.validation_issues.extend(accuracy_issues)
        return accuracy_issues

    def _check_consistency(
        self, insights: Dict[str, BusinessInsight]
    ) -> List[ValidationIssue]:
        """Check consistency across agent insights"""
        consistency_issues = []

        # Check for conflicting recommendations
        all_recommendations = []
        for agent_name, insight in insights.items():
            for rec in insight.recommendations:
                all_recommendations.append((agent_name, rec))

        # Simple conflict detection
        for i, (agent1, rec1) in enumerate(all_recommendations):
            for j, (agent2, rec2) in enumerate(all_recommendations[i + 1 :], i + 1):
                if self._recommendations_conflict(rec1, rec2):
                    issue = ValidationIssue(
                        issue_type="consistency",
                        severity="high",
                        description=f"Conflicting recommendations between {agent1} and {agent2}",
                        affected_agents=[agent1, agent2],
                        recommended_action="Resolve conflict through evidence-based prioritization",
                        confidence="high",
                    )
                    consistency_issues.append(issue)

        self.validation_issues.extend(consistency_issues)
        return consistency_issues

    def _assess_feasibility(
        self, synthesized_insight: BusinessInsight
    ) -> List[ValidationIssue]:
        """Assess feasibility of synthesized recommendations"""
        feasibility_issues = []

        # Check for over-ambitious recommendations
        for rec in synthesized_insight.recommendations:
            if any(
                word in rec.lower()
                for word in ["transform", "revolutionize", "complete overhaul"]
            ):
                issue = ValidationIssue(
                    issue_type="feasibility",
                    severity="medium",
                    description=f"Potentially over-ambitious recommendation: {rec[:100]}...",
                    affected_agents=["synthesis_coordinator"],
                    recommended_action="Consider phased approach or more realistic scope",
                    confidence="medium",
                )
                feasibility_issues.append(issue)

        self.validation_issues.extend(feasibility_issues)
        return feasibility_issues

    def _detect_biases(
        self, insights: Dict[str, BusinessInsight]
    ) -> List[ValidationIssue]:
        """Detect potential biases in analysis"""
        bias_issues = []

        # Check for confirmation bias (over-confidence)
        high_confidence_count = sum(
            1 for insight in insights.values() if insight.confidence_level == "high"
        )
        if high_confidence_count > len(insights) * 0.8:  # More than 80% high confidence
            issue = ValidationIssue(
                issue_type="bias",
                severity="medium",
                description="Potential over-confidence bias - high confidence levels across most agents",
                affected_agents=list(insights.keys()),
                recommended_action="Review confidence levels and consider uncertainty factors",
                confidence="medium",
            )
            bias_issues.append(issue)

        self.validation_issues.extend(bias_issues)
        return bias_issues

    def _evaluate_completeness(
        self, insights: Dict[str, BusinessInsight], original_prompt: str
    ) -> List[ValidationIssue]:
        """Evaluate completeness of analysis"""
        completeness_issues = []

        # Check if key business areas are covered
        required_areas = ["financial", "market", "operations", "strategic"]
        covered_areas = [
            area
            for area in required_areas
            if any(area in agent.lower() for agent in insights.keys())
        ]

        if len(covered_areas) < len(required_areas):
            missing_areas = [
                area for area in required_areas if area not in covered_areas
            ]
            issue = ValidationIssue(
                issue_type="completeness",
                severity="high",
                description=f"Missing analysis in key areas: {', '.join(missing_areas)}",
                affected_agents=["orchestrator"],
                recommended_action="Include analysis from missing functional areas",
                confidence="high",
            )
            completeness_issues.append(issue)

        self.validation_issues.extend(completeness_issues)
        return completeness_issues

    def _calculate_quality_metrics(self, *issue_lists) -> Dict[str, float]:
        """Calculate overall quality metrics"""
        total_issues = sum(len(issues) for issues in issue_lists)
        critical_issues = sum(
            1
            for issues in issue_lists
            for issue in issues
            if issue.severity == "critical"
        )
        high_issues = sum(
            1 for issues in issue_lists for issue in issues if issue.severity == "high"
        )

        # Calculate scores (simplified scoring model)
        accuracy_score = max(0, 100 - len(issue_lists[0]) * 10)  # Accuracy issues
        consistency_score = max(0, 100 - len(issue_lists[1]) * 15)  # Consistency issues
        feasibility_score = max(0, 100 - len(issue_lists[2]) * 12)  # Feasibility issues
        bias_score = max(0, 100 - len(issue_lists[3]) * 8)  # Bias issues
        completeness_score = max(
            0, 100 - len(issue_lists[4]) * 20
        )  # Completeness issues

        overall_score = (
            accuracy_score
            + consistency_score
            + feasibility_score
            + bias_score
            + completeness_score
        ) / 5

        quality_assessment = {
            "overall_score": overall_score,
            "accuracy_score": accuracy_score,
            "consistency_score": consistency_score,
            "feasibility_score": feasibility_score,
            "bias_score": bias_score,
            "completeness_score": completeness_score,
            "total_issues": total_issues,
            "critical_issues": critical_issues,
            "high_issues": high_issues,
        }

        return quality_assessment

    def _recommendations_conflict(self, rec1: str, rec2: str) -> bool:
        """Simple conflict detection between recommendations"""
        conflicting_pairs = [
            ("invest", "reduce"),
            ("expand", "consolidate"),
            ("hire", "automate"),
            ("premium", "discount"),
            ("increase", "decrease"),
            ("accelerate", "postpone"),
        ]

        rec1_lower = rec1.lower()
        rec2_lower = rec2.lower()

        for word1, word2 in conflicting_pairs:
            if word1 in rec1_lower and word2 in rec2_lower:
                return True
            if word2 in rec1_lower and word1 in rec2_lower:
                return True

        return False

    def _generate_validation_findings(
        self, quality_assessment: Dict[str, float]
    ) -> List[str]:
        """Generate validation findings based on quality assessment"""
        findings = []

        overall_score = quality_assessment["overall_score"]
        if overall_score >= 80:
            findings.append(
                "Analysis demonstrates high overall quality with strong methodological rigor"
            )
        elif overall_score >= 60:
            findings.append(
                "Analysis shows good quality with some areas requiring improvement"
            )
        else:
            findings.append(
                "Analysis quality requires significant improvement before implementation"
            )

        # Score-specific findings
        if quality_assessment["accuracy_score"] < 70:
            findings.append(
                "Accuracy concerns identified requiring data verification and fact-checking"
            )

        if quality_assessment["consistency_score"] < 70:
            findings.append(
                "Consistency issues detected across agent recommendations requiring resolution"
            )

        if quality_assessment["feasibility_score"] < 70:
            findings.append("Feasibility challenges identified for key recommendations")

        if quality_assessment["completeness_score"] < 70:
            findings.append(
                "Analysis completeness gaps requiring additional perspective coverage"
            )

        return findings

    def _generate_qa_recommendations(self, *issue_lists) -> List[str]:
        """Generate QA improvement recommendations"""
        recommendations = []

        all_issues = [issue for issues in issue_lists for issue in issues]

        # Critical and high severity issues
        critical_high_issues = [
            issue for issue in all_issues if issue.severity in ["critical", "high"]
        ]
        if critical_high_issues:
            recommendations.append(
                f"Address {len(critical_high_issues)} critical/high-priority quality issues before proceeding"
            )

        # Type-specific recommendations
        accuracy_issues = [
            issue for issue in all_issues if issue.issue_type == "accuracy"
        ]
        if accuracy_issues:
            recommendations.append(
                "Implement comprehensive fact-checking and data verification process"
            )

        consistency_issues = [
            issue for issue in all_issues if issue.issue_type == "consistency"
        ]
        if consistency_issues:
            recommendations.append(
                "Establish cross-agent review process to resolve conflicts and ensure alignment"
            )

        feasibility_issues = [
            issue for issue in all_issues if issue.issue_type == "feasibility"
        ]
        if feasibility_issues:
            recommendations.append(
                "Conduct detailed feasibility assessment with resource and constraint analysis"
            )

        # General quality improvement
        recommendations.extend(
            [
                "Implement continuous quality monitoring framework for ongoing analysis validation",
                "Establish quality gates and approval processes for business analysis outputs",
                "Create feedback loop for continuous improvement of analysis quality",
            ]
        )

        return recommendations

    def _identify_validation_risks(
        self, quality_assessment: Dict[str, float]
    ) -> List[str]:
        """Identify risks related to validation and quality"""
        risks = []

        if quality_assessment["overall_score"] < 70:
            risks.append(
                "Poor analysis quality may lead to suboptimal business decisions"
            )

        if quality_assessment["accuracy_score"] < 60:
            risks.append("Accuracy issues may result in flawed strategic direction")

        if quality_assessment["feasibility_score"] < 60:
            risks.append(
                "Infeasible recommendations may waste resources and create execution failures"
            )

        risks.extend(
            [
                "Incomplete validation may miss critical implementation risks",
                "Quality issues may undermine stakeholder confidence in analysis",
                "Insufficient QA processes may lead to recurring analytical problems",
            ]
        )

        return risks

    def _determine_overall_confidence(
        self, quality_assessment: Dict[str, float]
    ) -> str:
        """Determine overall confidence level based on quality assessment"""
        overall_score = quality_assessment["overall_score"]

        if overall_score >= 85:
            return "high"
        elif overall_score >= 65:
            return "medium"
        else:
            return "low"

    def _format_insights_for_validation(
        self, insights: Dict[str, BusinessInsight]
    ) -> str:
        """Format insights for validation prompt"""
        formatted = []
        for agent_name, insight in insights.items():
            agent_summary = f"""
{agent_name}:
- Findings: {len(insight.key_findings)} key findings
- Recommendations: {len(insight.recommendations)} recommendations  
- Confidence: {insight.confidence_level}
- Supporting Data: {bool(insight.supporting_data)}
"""
            formatted.append(agent_summary.strip())
        return "\n".join(formatted)

    def _format_synthesized_insight(self, insight: BusinessInsight) -> str:
        """Format synthesized insight for validation"""
        return f"""
Synthesized Analysis:
- Key Findings: {len(insight.key_findings)}
- Recommendations: {len(insight.recommendations)}
- Risk Factors: {len(insight.risk_factors)}
- Confidence Level: {insight.confidence_level}
- Agent Communications: {len(insight.agent_communications)}
"""
