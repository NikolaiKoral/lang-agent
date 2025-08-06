# Business Analyst Multi-Agent System

A comprehensive business intelligence framework using coordinated AI agents for sophisticated business analysis, strategic recommendations, and data-driven insights.

## 🚀 Quick Start

### Prerequisites

1. **Install Langroid** (if not already installed):
```bash
pip install langroid
# Or from source:
pip install -e .
```

2. **Set up your LLM API key**:
```bash
export OPENAI_API_KEY="your-api-key-here"
```

### Running the System

#### Option 1: Simple Run Script
```bash
python examples/run_business_analyst.py

# With custom data:
python examples/run_business_analyst.py --data "Your business data"

# Using GPT-3.5 (lower cost):
python examples/run_business_analyst.py --gpt35
```

#### Option 2: Python Code
```python
from langroid.agent.special.business_analyst import (
    BusinessOrchestratorAgent,
    BusinessOrchestratorConfig
)

# Initialize orchestrator
config = BusinessOrchestratorConfig()
orchestrator = BusinessOrchestratorAgent(config)

# Run analysis
results = orchestrator.execute_comprehensive_analysis(
    data_context="Your business data here...",
    analysis_prompt="Analyze financial performance and market opportunities"
)

# Access results
print(results["final_report"]["executive_summary"])
```

## 🤖 Available Agents

### Core Specialist Agents

1. **Financial Analyst** - Financial modeling, ROI analysis, profitability assessment
2. **Market Research Analyst** - Market analysis, competitive intelligence, customer insights
3. **Operations Analyst** - Process optimization, efficiency metrics, supply chain analysis
4. **Strategic Analyst** - Strategic planning, competitive positioning, growth strategies
5. **Synthesis Coordinator** - Multi-agent insight integration and conflict resolution
6. **QA Validator** - Quality assurance, validation, and bias detection
7. **Business Orchestrator** - Master coordinator for complete workflow management

## 📊 Example Use Cases

### Financial Performance Analysis
```python
from langroid.agent.special.business_analyst import (
    FinancialAnalystAgent,
    FinancialAnalystConfig
)

config = FinancialAnalystConfig()
agent = FinancialAnalystAgent(config)

insight = agent.analyze_financial_data(
    data_context="Q4 Revenue: $2.5M, Costs: $1.5M, Growth: 15% YoY",
    analysis_prompt="Analyze profitability and identify optimization opportunities"
)
```

### Market Opportunity Assessment
```python
from langroid.agent.special.business_analyst import (
    MarketResearchAnalystAgent,
    MarketResearchAnalystConfig
)

config = MarketResearchAnalystConfig()
agent = MarketResearchAnalystAgent(config)

insight = agent.analyze_market_data(
    data_context="Market size: $50B, Our share: 2%, Competitors: 15",
    analysis_prompt="Identify market expansion opportunities"
)
```

### Comprehensive Multi-Agent Analysis
```python
orchestrator = BusinessOrchestratorAgent()

# Select specific agents for focused analysis
results = orchestrator.execute_comprehensive_analysis(
    data_context=business_data,
    analysis_prompt="Strategic growth analysis",
    selected_agents=["financial_analyst", "market_analyst", "strategic_analyst"]
)
```

## 🛠️ Configuration Options

### Using Different LLM Providers

```python
from langroid.language_models.openai_gpt import OpenAIGPTConfig

# GPT-3.5 (lower cost)
llm_config = OpenAIGPTConfig(
    chat_model="gpt-3.5-turbo",
    temperature=0.1
)

# Configure orchestrator with custom LLM
config = BusinessOrchestratorConfig()
config.llm = llm_config
orchestrator = BusinessOrchestratorAgent(config)
```

### Workflow Configuration

```python
config = BusinessOrchestratorConfig(
    parallel_execution=False,       # Sequential agent execution
    quality_gates=True,             # Enable validation checkpoints
    comprehensive_synthesis=True,   # Full synthesis of insights
    default_agents=[                # Specify which agents to use
        "financial_analyst",
        "market_analyst",
        "synthesis_coordinator",
        "qa_validator"
    ]
)
```

## 📁 Project Structure

```
langroid/agent/special/business_analyst/
├── base_business_agent.py          # Base agent class and common functionality
├── financial_analyst_agent.py      # Financial analysis specialist
├── market_research_agent.py        # Market research specialist
├── operations_analyst_agent.py     # Operations analysis specialist
├── strategic_analyst_agent.py      # Strategic planning specialist
├── synthesis_coordinator_agent.py  # Multi-agent synthesis
├── qa_validator_agent.py          # Quality assurance and validation
├── orchestrator_agent.py          # Master orchestration
└── tools/
    ├── data_foundation_tool.py    # Data structure analysis
    ├── business_context_tool.py   # Context extraction
    ├── insight_synthesis_tool.py  # Insight combination
    └── web_research_tool.py       # Web research capabilities
```

## 🧪 Testing

Run the test suite:
```bash
pytest tests/main/test_business_analyst_system.py -v
```

## 📈 Output Structure

The system returns a comprehensive analysis dictionary containing:

```python
{
    "specialist_insights": {
        "financial_analyst": BusinessInsight(...),
        "market_analyst": BusinessInsight(...),
        # ... other specialist insights
    },
    "synthesized_insight": BusinessInsight(...),  # Integrated insights
    "qa_validation": BusinessInsight(...),        # Quality validation
    "final_report": {
        "executive_summary": str,
        "key_findings": List[str],
        "strategic_recommendations": List[Dict],
        "implementation_roadmap": Dict,
        "risk_assessment": Dict,
        "success_metrics": List[Dict]
    }
}
```

## 🔧 Advanced Features

### Custom Tool Integration
```python
from langroid.agent.tool_message import ToolMessage

class CustomAnalysisTool(ToolMessage):
    request: str = "custom_analysis"
    
    def handle(self) -> str:
        # Your custom analysis logic
        return "Analysis results"

# Enable tool for agent
agent.enable_message(CustomAnalysisTool)
```

### MCP Integration (Future)
The system includes framework for MCP (Model Context Protocol) integration for enhanced data access and real-time monitoring capabilities.

## 📚 Documentation

- [Architecture Overview](docs/notes/business-analyst-multi-agent-system.md)
- [API Reference](docs/api/)
- [Examples](examples/business_analyst_demo.py)

## 🤝 Contributing

Contributions are welcome! Please see the main Langroid contributing guidelines.

## 📄 License

This is part of the Langroid project. See the main LICENSE file for details.

## 🆘 Support

- [GitHub Issues](https://github.com/langroid/langroid/issues)
- [Discussions](https://github.com/langroid/langroid/discussions)

---

Built with ❤️ using [Langroid](https://github.com/langroid/langroid)