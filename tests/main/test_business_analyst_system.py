"""
Tests for Business Analyst Multi-Agent System

Test the core functionality of the business analyst system including:
- Agent initialization and configuration
- Tool functionality and integration
- Multi-agent coordination and workflow
- Data foundation building and analysis
"""

from unittest.mock import patch

import pytest

from langroid.agent.special.business_analyst import (
    BaseBusinessAgent,
    BaseBusinessAgentConfig,
    BusinessAnalysisType,
    BusinessInsight,
    BusinessOrchestratorAgent,
    BusinessOrchestratorConfig,
    DataFoundationTool,
    FinancialAnalystAgent,
    FinancialAnalystConfig,
    FinancialRatioTool,
    MarketResearchAnalystAgent,
    MarketResearchAnalystConfig,
    QAValidatorAgent,
    QAValidatorConfig,
    ROICalculatorTool,
    SynthesisCoordinatorAgent,
    SynthesisCoordinatorConfig,
)


class TestBaseBusinessAgent:
    """Test the base business agent functionality"""

    def test_base_agent_initialization(self):
        """Test basic agent initialization"""
        config = BaseBusinessAgentConfig(
            agent_type=BusinessAnalysisType.FINANCIAL,
            expertise_areas=["financial modeling", "risk assessment"],
            name="Test Financial Agent",
        )

        agent = BaseBusinessAgent(config)

        assert agent.agent_type == BusinessAnalysisType.FINANCIAL
        assert agent.expertise_areas == ["financial modeling", "risk assessment"]
        assert agent.collaboration_enabled is True
        assert len(agent.insights_history) == 0
        assert len(agent.communication_log) == 0

    def test_business_insight_creation(self):
        """Test BusinessInsight model creation"""
        insight = BusinessInsight(
            agent_type=BusinessAnalysisType.FINANCIAL,
            agent_name="Test Agent",
            key_findings=["Finding 1", "Finding 2"],
            recommendations=["Rec 1", "Rec 2"],
            risk_factors=["Risk 1"],
            confidence_level="high",
        )

        assert insight.agent_type == BusinessAnalysisType.FINANCIAL
        assert len(insight.key_findings) == 2
        assert len(insight.recommendations) == 2
        assert len(insight.risk_factors) == 1
        assert insight.confidence_level == "high"

    def test_generate_system_message(self):
        """Test system message generation"""
        config = BaseBusinessAgentConfig(
            agent_type=BusinessAnalysisType.MARKET_RESEARCH,
            expertise_areas=["market analysis", "competitive intelligence"],
        )
        agent = BaseBusinessAgent(config)

        system_message = agent.generate_system_message()

        assert "Market Research business analyst" in system_message
        assert "market analysis" in system_message
        assert "competitive intelligence" in system_message

    def test_process_business_data(self):
        """Test basic business data processing"""
        config = BaseBusinessAgentConfig(agent_type=BusinessAnalysisType.FINANCIAL)
        agent = BaseBusinessAgent(config)

        insight = agent.process_business_data(
            data_context="Test financial data", analysis_prompt="Analyze profitability"
        )

        assert isinstance(insight, BusinessInsight)
        assert insight.agent_type == BusinessAnalysisType.FINANCIAL
        assert len(insight.key_findings) > 0


class TestSpecialistAgents:
    """Test specialist agent implementations"""

    def test_financial_analyst_initialization(self):
        """Test financial analyst agent initialization"""
        config = FinancialAnalystConfig()
        agent = FinancialAnalystAgent(config)

        assert agent.agent_type == BusinessAnalysisType.FINANCIAL
        assert "Financial modeling and analysis" in agent.expertise_areas
        assert "ROI and NPV calculations" in agent.expertise_areas

    def test_market_research_analyst_initialization(self):
        """Test market research analyst initialization"""
        config = MarketResearchAnalystConfig()
        agent = MarketResearchAnalystAgent(config)

        assert agent.agent_type == BusinessAnalysisType.MARKET_RESEARCH
        assert "Market analysis and sizing" in agent.expertise_areas
        assert "Competitive intelligence and benchmarking" in agent.expertise_areas
        assert config.web_research_enabled is True

    def test_synthesis_coordinator_initialization(self):
        """Test synthesis coordinator initialization"""
        config = SynthesisCoordinatorConfig()
        agent = SynthesisCoordinatorAgent(config)

        assert agent.agent_type == BusinessAnalysisType.SYNTHESIS
        assert "Multi-perspective insight integration" in agent.expertise_areas
        assert len(agent.processed_insights) == 0
        assert len(agent.identified_conflicts) == 0

    def test_qa_validator_initialization(self):
        """Test QA validator initialization"""
        config = QAValidatorConfig()
        agent = QAValidatorAgent(config)

        assert agent.agent_type == BusinessAnalysisType.QA_VALIDATION
        assert "Analysis quality assurance and validation" in agent.expertise_areas
        assert len(agent.validation_issues) == 0
        assert len(agent.quality_metrics) == 0


class TestBusinessTools:
    """Test business analysis tools"""

    def test_data_foundation_tool(self):
        """Test data foundation tool functionality"""
        tool = DataFoundationTool(
            data_content="Revenue,Cost,Profit\n1000,600,400\n1200,700,500",
            analysis_context="Financial analysis of Q4 performance",
            include_recommendations=True,
        )

        result = tool.handle()

        assert "Data Foundation Analysis:" in result
        assert "foundation_quality" in result
        assert "analysis_readiness" in result

    def test_financial_ratio_tool(self):
        """Test financial ratio calculation tool"""
        tool = FinancialRatioTool(
            revenue=1000000.0, costs=600000.0, assets=2000000.0, liabilities=800000.0
        )

        result = tool.handle()

        assert "Financial Ratios Calculated:" in result
        assert "profit_margin" in result
        assert "debt_to_asset_ratio" in result

    def test_roi_calculator_tool(self):
        """Test ROI calculator tool"""
        tool = ROICalculatorTool(
            investment_cost=100000.0,
            annual_benefit=30000.0,
            project_years=5,
            discount_rate=0.1,
        )

        result = tool.handle()

        assert "Investment Analysis Results:" in result
        assert "ROI:" in result
        assert "Payback Period:" in result
        assert "NPV:" in result


class TestOrchestrator:
    """Test business orchestrator functionality"""

    def test_orchestrator_initialization(self):
        """Test orchestrator initialization"""
        config = BusinessOrchestratorConfig()
        orchestrator = BusinessOrchestratorAgent(config)

        assert "financial_analyst" in orchestrator.specialist_agents
        assert "market_analyst" in orchestrator.specialist_agents
        assert "synthesis_coordinator" in orchestrator.specialist_agents
        assert "qa_validator" in orchestrator.specialist_agents
        assert orchestrator.current_workflow is None

    def test_orchestrator_agent_setup(self):
        """Test orchestrator specialist agent setup"""
        config = BusinessOrchestratorConfig()
        orchestrator = BusinessOrchestratorAgent(config)

        # Check that specialist agents are properly initialized
        financial_agent = orchestrator.specialist_agents["financial_analyst"]
        assert isinstance(financial_agent, FinancialAnalystAgent)

        market_agent = orchestrator.specialist_agents["market_analyst"]
        assert isinstance(market_agent, MarketResearchAnalystAgent)

        synthesis_agent = orchestrator.specialist_agents["synthesis_coordinator"]
        assert isinstance(synthesis_agent, SynthesisCoordinatorAgent)

        qa_agent = orchestrator.specialist_agents["qa_validator"]
        assert isinstance(qa_agent, QAValidatorAgent)


class TestWorkflowIntegration:
    """Test integrated workflow functionality"""

    def test_data_foundation_building(self):
        """Test data foundation building process"""
        config = BusinessOrchestratorConfig()
        orchestrator = BusinessOrchestratorAgent(config)

        sample_data = """
        Click & Collect Analysis
        Store,Orders,Revenue
        Copenhagen,1000,150000
        Aarhus,800,120000
        """

        # Test data foundation building
        foundation = orchestrator._build_data_foundation(
            sample_data, "Analyze Click & Collect performance"
        )

        assert "data_summary" in foundation
        assert "business_context" in foundation
        assert "analysis_scope" in foundation
        assert "foundation_quality" in foundation

    def test_specialist_analysis_coordination(self):
        """Test specialist agent analysis coordination"""
        config = BusinessOrchestratorConfig()
        orchestrator = BusinessOrchestratorAgent(config)

        sample_data = "Revenue: 1M, Costs: 600K, Market Share: 5%"
        analysis_prompt = "Analyze financial and market performance"

        # Mock the specialist agent methods to avoid actual LLM calls
        with patch.object(
            orchestrator.specialist_agents["financial_analyst"],
            "analyze_financial_data",
        ) as mock_financial:
            mock_financial.return_value = BusinessInsight(
                agent_type=BusinessAnalysisType.FINANCIAL,
                agent_name="Financial Analyst",
                key_findings=["Strong profitability"],
                recommendations=["Maintain margins"],
                confidence_level="high",
            )

            with patch.object(
                orchestrator.specialist_agents["market_analyst"], "analyze_market_data"
            ) as mock_market:
                mock_market.return_value = BusinessInsight(
                    agent_type=BusinessAnalysisType.MARKET_RESEARCH,
                    agent_name="Market Analyst",
                    key_findings=["Growing market share"],
                    recommendations=["Expand marketing"],
                    confidence_level="medium",
                )

                data_foundation = {"foundation_quality": "high"}
                insights = orchestrator._execute_specialist_analysis(
                    sample_data, analysis_prompt, None, data_foundation
                )

                assert "financial_analyst" in insights
                assert "market_analyst" in insights
                assert mock_financial.called
                assert mock_market.called

    def test_analysis_workflow_states(self):
        """Test analysis workflow state management"""
        config = BusinessOrchestratorConfig()
        orchestrator = BusinessOrchestratorAgent(config)

        # Test workflow initialization
        from langroid.agent.special.business_analyst.orchestrator_agent import (
            AnalysisPhase,
            AnalysisWorkflow,
        )

        workflow = AnalysisWorkflow(
            workflow_id="test_001", current_phase=AnalysisPhase.INITIALIZATION
        )

        assert workflow.workflow_id == "test_001"
        assert workflow.current_phase == AnalysisPhase.INITIALIZATION
        assert len(workflow.active_agents) == 0
        assert len(workflow.completed_agents) == 0
        assert workflow.total_progress == 0.0


class TestQualityAssurance:
    """Test quality assurance and validation"""

    def test_insight_validation_quality(self):
        """Test insight quality validation"""
        config = BaseBusinessAgentConfig()
        agent = BaseBusinessAgent(config)

        # Test high-quality insight
        high_quality_insight = BusinessInsight(
            agent_type=BusinessAnalysisType.FINANCIAL,
            agent_name="Test Agent",
            key_findings=["Finding 1", "Finding 2", "Finding 3"],
            recommendations=["Rec 1", "Rec 2", "Rec 3"],
            risk_factors=["Risk 1", "Risk 2"],
            supporting_data={"data": "extensive"},
            confidence_level="high",
        )

        validation = agent.validate_insight_quality(high_quality_insight)

        assert validation["completeness_score"] >= 75
        assert validation["overall_quality"] in ["medium", "high"]

        # Test low-quality insight
        low_quality_insight = BusinessInsight(
            agent_type=BusinessAnalysisType.FINANCIAL,
            agent_name="Test Agent",
            key_findings=["Single finding"],
            recommendations=[],
            risk_factors=[],
            confidence_level="low",
        )

        validation = agent.validate_insight_quality(low_quality_insight)

        assert validation["completeness_score"] < 75
        assert validation["overall_quality"] == "low"

    def test_synthesis_with_multiple_insights(self):
        """Test synthesis with multiple agent insights"""
        config = BaseBusinessAgentConfig()
        agent = BaseBusinessAgent(config)

        own_insight = BusinessInsight(
            agent_type=BusinessAnalysisType.FINANCIAL,
            agent_name="Financial Agent",
            key_findings=["Profitability strong"],
            recommendations=["Maintain margins"],
            confidence_level="high",
        )

        other_insights = {
            "market_agent": BusinessInsight(
                agent_type=BusinessAnalysisType.MARKET_RESEARCH,
                agent_name="Market Agent",
                key_findings=["Market growth potential"],
                recommendations=["Expand presence"],
                confidence_level="medium",
            )
        }

        synthesized = agent.synthesize_with_other_insights(own_insight, other_insights)

        assert len(synthesized.agent_communications) > 0
        assert any("Market Agent" in comm for comm in synthesized.agent_communications)


@pytest.fixture
def sample_business_data():
    """Fixture providing sample business data for tests"""
    return {
        "financial_data": """
        Quarter,Revenue,Costs,Profit
        Q1,1000000,600000,400000
        Q2,1200000,700000,500000
        Q3,1100000,650000,450000
        Q4,1300000,750000,550000
        """,
        "market_data": """
        Segment,Market_Size,Growth_Rate,Our_Share
        Digital,5000000000,15.2,2.1
        Traditional,8000000000,3.4,1.8
        Emerging,2000000000,25.7,0.5
        """,
        "analysis_context": "Comprehensive business performance analysis for strategic planning",
    }


class TestIntegrationScenarios:
    """Test end-to-end integration scenarios"""

    def test_basic_financial_analysis_scenario(self, sample_business_data):
        """Test basic financial analysis scenario"""
        config = FinancialAnalystConfig()
        agent = FinancialAnalystAgent(config)

        # Test financial data analysis
        insight = agent.analyze_financial_data(
            sample_business_data["financial_data"],
            "Analyze quarterly financial performance and identify trends",
            None,
        )

        assert isinstance(insight, BusinessInsight)
        assert insight.agent_type == BusinessAnalysisType.FINANCIAL
        assert len(insight.key_findings) > 0
        assert len(insight.recommendations) > 0
        assert insight.confidence_level in ["low", "medium", "high"]

    def test_market_analysis_scenario(self, sample_business_data):
        """Test market analysis scenario"""
        config = MarketResearchAnalystConfig()
        agent = MarketResearchAnalystAgent(config)

        # Test market data analysis
        insight = agent.analyze_market_data(
            sample_business_data["market_data"],
            "Evaluate market opportunities and competitive positioning",
            None,
        )

        assert isinstance(insight, BusinessInsight)
        assert insight.agent_type == BusinessAnalysisType.MARKET_RESEARCH
        assert len(insight.key_findings) > 0
        assert len(insight.recommendations) > 0
        assert "calculate_market_size" in insight.tool_requests

    def test_synthesis_scenario(self, sample_business_data):
        """Test multi-agent synthesis scenario"""
        synthesis_config = SynthesisCoordinatorConfig()
        synthesis_agent = SynthesisCoordinatorAgent(synthesis_config)

        # Create mock specialist insights
        financial_insight = BusinessInsight(
            agent_type=BusinessAnalysisType.FINANCIAL,
            agent_name="Financial Analyst",
            key_findings=["Revenue growth of 30% in Q4", "Profit margins improving"],
            recommendations=["Maintain investment strategy", "Optimize cost structure"],
            confidence_level="high",
        )

        market_insight = BusinessInsight(
            agent_type=BusinessAnalysisType.MARKET_RESEARCH,
            agent_name="Market Analyst",
            key_findings=[
                "Digital segment growing 15.2%",
                "Emerging markets show 25.7% growth",
            ],
            recommendations=[
                "Focus on digital transformation",
                "Enter emerging markets",
            ],
            confidence_level="medium",
        )

        specialist_insights = {
            "financial_analyst": financial_insight,
            "market_analyst": market_insight,
        }

        # Test synthesis
        synthesized = synthesis_agent.synthesize_agent_insights(
            specialist_insights,
            sample_business_data["financial_data"],
            "Provide integrated strategic recommendations",
        )

        assert isinstance(synthesized, BusinessInsight)
        assert synthesized.agent_type == BusinessAnalysisType.SYNTHESIS
        assert len(synthesized.key_findings) > 0
        assert len(synthesized.recommendations) > 0
        assert len(synthesized.agent_communications) > 0


if __name__ == "__main__":
    """Run tests directly"""
    pytest.main([__file__, "-v"])
