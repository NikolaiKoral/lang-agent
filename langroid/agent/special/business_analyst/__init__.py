"""
Business Analyst Multi-Agent System for Langroid

This module provides a comprehensive business analysis framework using multiple
specialized AI agents that collaborate to provide thorough business insights,
strategic recommendations, and data-driven analysis.

Key Components:
- Specialized analyst agents (Financial, Market, Operations, Strategic, etc.)
- Multi-agent orchestration and coordination
- Advanced data processing and foundation building
- MCP tool integration for external data sources
- Quality assurance and validation systems
"""

from .base_business_agent import (
    BaseBusinessAgent,
    BaseBusinessAgentConfig,
    BusinessAnalysisType,
    BusinessInsight,
    AgentCommunicationTool,
    DataFoundationTool as BaseDataFoundationTool,
)
from .financial_analyst_agent import (
    FinancialAnalystAgent,
    FinancialAnalystConfig,
    FinancialRatioTool,
    ROICalculatorTool,
)
from .market_research_agent import (
    MarketResearchAnalystAgent,
    MarketResearchAnalystConfig,
    MarketSizingTool,
    CompetitorAnalysisTool,
    CustomerSegmentationTool,
)
from .operations_analyst_agent import (
    OperationsAnalystAgent,
    OperationsAnalystConfig,
    ProcessOptimizationTool,
    EfficiencyMetricsTool,
    SupplyChainAnalysisTool,
)
from .strategic_analyst_agent import (
    StrategicAnalystAgent,
    StrategicAnalystConfig,
    CompetitiveAnalysisTool,
    GrowthStrategyTool,
    StrategicPlanningTool,
)
from .synthesis_coordinator_agent import (
    SynthesisCoordinatorAgent,
    SynthesisCoordinatorConfig,
    InsightIntegrationTool,
    ConflictResolutionTool,
    PatternRecognitionTool,
)
from .qa_validator_agent import (
    QAValidatorAgent,
    QAValidatorConfig,
    AccuracyValidationTool,
    ConsistencyCheckTool,
    FeasibilityAssessmentTool,
)
from .orchestrator_agent import (
    BusinessOrchestratorAgent,
    BusinessOrchestratorConfig,
    WorkflowManagementTool,
    AgentCoordinationTool,
    ProgressTrackingTool,
)

# Import tools
from .tools.data_foundation_tool import DataFoundationTool
from .tools.business_context_tool import BusinessContextTool, IndustryContextTool
from .tools.insight_synthesis_tool import (
    InsightSynthesisTool,
    ConflictResolutionTool as SynthesisConflictResolutionTool,
)
from .tools.web_research_tool import (
    WebResearchTool,
    MCPIntegrationTool,
    CompetitorIntelligenceTool,
)

__all__ = [
    # Base classes
    "BaseBusinessAgent",
    "BaseBusinessAgentConfig",
    "BusinessAnalysisType",
    "BusinessInsight",
    "AgentCommunicationTool",
    # Specialist agents
    "FinancialAnalystAgent",
    "FinancialAnalystConfig",
    "MarketResearchAnalystAgent",
    "MarketResearchAnalystConfig",
    "OperationsAnalystAgent",
    "OperationsAnalystConfig",
    "StrategicAnalystAgent",
    "StrategicAnalystConfig",
    "SynthesisCoordinatorAgent",
    "SynthesisCoordinatorConfig",
    "QAValidatorAgent",
    "QAValidatorConfig",
    # Orchestrator
    "BusinessOrchestratorAgent",
    "BusinessOrchestratorConfig",
    # Core Tools
    "DataFoundationTool",
    "BusinessContextTool",
    "IndustryContextTool",
    "InsightSynthesisTool",
    "SynthesisConflictResolutionTool",
    "WebResearchTool",
    "MCPIntegrationTool",
    "CompetitorIntelligenceTool",
    # Financial Analysis Tools
    "FinancialRatioTool",
    "ROICalculatorTool",
    # Market Research Tools
    "MarketSizingTool",
    "CompetitorAnalysisTool",
    "CustomerSegmentationTool",
    # Operations Analysis Tools
    "ProcessOptimizationTool",
    "EfficiencyMetricsTool",
    "SupplyChainAnalysisTool",
    # Strategic Analysis Tools
    "CompetitiveAnalysisTool",
    "GrowthStrategyTool",
    "StrategicPlanningTool",
    # Synthesis and Coordination Tools
    "InsightIntegrationTool",
    "ConflictResolutionTool",
    "PatternRecognitionTool",
    # Quality Assurance Tools
    "AccuracyValidationTool",
    "ConsistencyCheckTool",
    "FeasibilityAssessmentTool",
    # Orchestration Tools
    "WorkflowManagementTool",
    "AgentCoordinationTool",
    "ProgressTrackingTool",
]
