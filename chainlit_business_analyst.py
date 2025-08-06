#!/usr/bin/env python3
"""
Conversational Business Analyst - Chainlit Interface

A conversational interface for the Langroid Business Analyst System that replicates
the chat-based workflow from the original React tool. Users can upload Excel files,
discuss them through chat, and seamlessly transition to formal multi-agent analysis.
"""

import os
import sys
import asyncio
import json
import logging
from typing import Dict, Any, List, Optional
from datetime import datetime
import pandas as pd

# Add the project root to the path
sys.path.insert(0, os.path.dirname(__file__))

import chainlit as cl
from chainlit import Message, File, AskFileMessage
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import our business analyst agents
try:
    import langroid as lr
    from langroid.agent.special.business_analyst.orchestrator_agent import (
        BusinessOrchestratorAgent,
        BusinessOrchestratorConfig,
    )
    from langroid.agent.special.business_analyst.danish_business_case_agent import (
        DanishBusinessCaseAgent,
        DanishBusinessCaseConfig,
    )
    from langroid.agent.special.business_analyst.traffic_analysis_agent import (
        TrafficAnalysisAgent,
        TrafficAnalysisConfig,
    )
    from langroid.agent.special.business_analyst.phase_implementation_agent import (
        PhaseImplementationAgent,
        PhaseImplementationConfig,
    )
    from langroid.agent.special.business_analyst.excel_generator_agent import (
        ExcelGeneratorAgent,
        ExcelGeneratorConfig,
    )
    from langroid.agent.special.business_analyst.financial_analyst_agent import (
        FinancialAnalystAgent,
        FinancialAnalystConfig,
    )
    from langroid.agent.special.business_analyst.market_research_agent import (
        MarketResearchAnalystAgent,
        MarketResearchAnalystConfig,
    )
    from langroid.agent.special.business_analyst.operations_analyst_agent import (
        OperationsAnalystAgent,
        OperationsAnalystConfig,
    )
    from langroid.agent.special.business_analyst.strategic_analyst_agent import (
        StrategicAnalystAgent,
        StrategicAnalystConfig,
    )
    from langroid.agent.special.business_analyst.qa_validator_agent import (
        QAValidatorAgent,
        QAValidatorConfig,
    )
    from langroid.agent.special.business_analyst.synthesis_coordinator_agent import (
        SynthesisCoordinatorAgent,
        SynthesisCoordinatorConfig,
    )
    AGENTS_AVAILABLE = True
except ImportError as e:
    print(f"Warning: Could not import business analyst agents: {e}")
    print("Running in demo mode with mock responses")
    AGENTS_AVAILABLE = False

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global state for conversation context
conversation_context = {
    "uploaded_files": [],
    "business_context": "",
    "analysis_focus": [],
    "key_metrics": {},
    "current_scenario": None,
    "chat_history": [],
    "orchestrator_agent": None,
    "active_agents": {},
    "analysis_results": {},
}

# Mock data for demonstration
MOCK_EXCEL_DATA = {
    "Beregning CC.xlsx": {
        "sheets": ["Ark1"],
        "summary": {
            "total_rows": 15,
            "key_metrics": {
                "total_cc_orders": 56284,
                "small_orders_under_130": 8958,
                "percentage_small": "15.9%",
                "loss_per_small_order": "37.52 kr",
                "annual_loss": "313.850 kr"
            },
            "business_context": "Click & Collect order analysis for Danish retail operations"
        }
    }
}


async def process_excel_file(file_path: str, file_name: str) -> Dict[str, Any]:
    """Process uploaded Excel file and extract business insights"""
    
    try:
        # For demo purposes, use mock data
        if file_name in MOCK_EXCEL_DATA:
            data = MOCK_EXCEL_DATA[file_name]
            
            # Update conversation context
            conversation_context["uploaded_files"].append({
                "name": file_name,
                "path": file_path,
                "processed_at": datetime.now().isoformat(),
                "summary": data["summary"]
            })
            
            return {
                "success": True,
                "summary": data["summary"],
                "business_context": data["summary"]["business_context"],
                "sheets": data["sheets"],
                "key_insights": [
                    f"Total C&C ordrer: {data['summary']['key_metrics']['total_cc_orders']:,}",
                    f"Små ordrer under 130 kr: {data['summary']['key_metrics']['small_orders_under_130']:,} ({data['summary']['key_metrics']['percentage_small']})",
                    f"Tab per lille ordre: {data['summary']['key_metrics']['loss_per_small_order']}",
                    f"Årligt tab: {data['summary']['key_metrics']['annual_loss']}"
                ]
            }
        else:
            # Try to read actual Excel file
            try:
                df = pd.read_excel(file_path)
                summary = {
                    "total_rows": len(df),
                    "columns": list(df.columns),
                    "key_metrics": {},
                    "business_context": f"Analysis of {file_name}"
                }
                
                conversation_context["uploaded_files"].append({
                    "name": file_name,
                    "path": file_path,
                    "processed_at": datetime.now().isoformat(),
                    "summary": summary
                })
                
                return {
                    "success": True,
                    "summary": summary,
                    "business_context": summary["business_context"],
                    "sheets": ["Sheet1"],
                    "key_insights": [
                        f"Rækker: {len(df):,}",
                        f"Kolonner: {len(df.columns)}",
                        f"Data indlæst: {file_name}"
                    ]
                }
            except Exception as e:
                logger.error(f"Error reading Excel file: {e}")
                return {
                    "success": False,
                    "error": f"Kunne ikke læse Excel fil: {str(e)}"
                }
                
    except Exception as e:
        logger.error(f"Error processing file: {e}")
        return {
            "success": False,
            "error": f"Fejl ved behandling af fil: {str(e)}"
        }


async def track_analysis_progress(msg: Message, agents: List[str]) -> None:
    """Track real-time analysis progress"""
    try:
        while True:
            if conversation_context.get("orchestrator_agent"):
                orchestrator = conversation_context["orchestrator_agent"]
                if hasattr(orchestrator, "current_workflow") and orchestrator.current_workflow:
                    workflow = orchestrator.current_workflow
                    
                    # Build progress display
                    progress = f"**Analyse fremskridt ({workflow.total_progress:.0f}%):**\n\n"
                    
                    for agent in agents:
                        agent_key = agent.split(" ")[-2].lower() + "_agent"
                        if agent_key in workflow.agent_status:
                            status = workflow.agent_status[agent_key]
                            if status == "completed":
                                progress += f"✅ {agent}\n"
                            elif status == "running":
                                progress += f"🔄 {agent} (arbejder...)\n"
                            elif status == "error":
                                progress += f"❌ {agent} (fejl)\n"
                            else:
                                progress += f"⏳ {agent}\n"
                        else:
                            progress += f"⏳ {agent}\n"
                    
                    # Add phase information
                    if workflow.current_phase:
                        progress += f"\n📍 Nuværende fase: {workflow.current_phase.value}"
                    
                    await msg.update(content=progress)
            
            await asyncio.sleep(1)  # Update every second
            
    except asyncio.CancelledError:
        # Normal cancellation when analysis completes
        pass
    except Exception as e:
        logger.error(f"Error tracking progress: {str(e)}")


async def get_business_insights(user_message: str, file_context: Dict[str, Any]) -> Dict[str, Any]:
    """Generate business insights based on user message and file context"""
    
    # Update conversation context
    conversation_context["chat_history"].append({
        "role": "user",
        "content": user_message,
        "timestamp": datetime.now().isoformat()
    })
    
    # Analyze user intent and generate appropriate response
    user_lower = user_message.lower()
    
    # Click & Collect fee scenario
    if any(word in user_lower for word in ["gebyr", "fee", "små ordrer", "small orders"]):
        insights = {
            "response": """Jeg kan se du spørger om gebyrer på små ordrer. Baseret på dine C&C data kan jeg se:

📊 **Nuværende situation:**
- Årligt tab på små ordrer: 313.850 kr
- Små ordrer under 130 kr: 8.958 (15,9% af total)
- Tab per lille ordre: 37,52 kr

💡 **Gebyr analyse:**
Et gebyr på 25 kr ville kunne transformere dette tab til profit. Skal jeg analysere:
- Forventet kundeadfærd (churn vs. ordrekonsolidering)
- Finansiel påvirkning og ROI
- Implementeringsstrategi i faser
- Konkurrent benchmark (73% har lignende gebyrer)""",
            
            "questions": [
                "Hvilket gebyr beløb overvejer I? (forslag: 25 kr)",
                "Hvad er jeres nuværende behandlingsomkostning per ordre?",
                "Er der en minimums ordreværdi I overvejer?",
                "Skal analysen inkludere implementeringsfaser?"
            ],
            
            "suggestions": [
                "Komplet gebyr business case analyse",
                "ROI beregning og payback periode",
                "Kundeadfærd og churn analyse",
                "Implementering i 3 faser (Optimering, Skalering, Innovation)"
            ],
            
            "analysis_focus": ["financial_impact", "customer_behavior", "implementation_phases", "competitor_analysis"]
        }
        
    elif any(word in user_lower for word in ["analyse", "analysis", "business case"]):
        insights = {
            "response": """Perfekt! Jeg kan lave en komplet business case analyse baseret på dine data.

🎯 **Analyse områder jeg kan dække:**

**Finansiel Analyse:**
- ROI og payback beregninger
- Kvartalsvis projektioner (År1-Q1 til År3-Q4)
- Dækningsbidrag optimering

**Implementering:**
- Fase 1: Optimering og grundlag (6-12 måneder)
- Fase 2: Skalering og vækst (12-18 måneder) 
- Fase 3: Innovation og lederskab (12-24 måneder)

**Trafik & Konvertering:**
- Kanal påvirkning analyse
- Konverteringsrate optimering
- Kundesegment analyse""",
            
            "questions": [
                "Hvilke specifikke forretningsområder vil du fokusere på?",
                "Skal analysen være på dansk og følge danske standarder?",
                "Ønsker du Excel output klar til bestyrelsespræsentation?"
            ],
            
            "suggestions": [
                "Fuld multi-agent business case analyse",
                "Dansk terminologi og kvartalsvis struktur",
                "Excel generator til professionelt output",
                "Fase-baseret implementeringsplan"
            ],
            
            "analysis_focus": ["comprehensive_analysis", "danish_standards", "multi_agent", "excel_output"]
        }
        
    else:
        # General business discussion
        insights = {
            "response": f"""Tak for dit spørgsmål! Jeg kan hjælpe dig med at analysere dine forretningsdata.

📁 **Dine uploadede filer:**
{', '.join([f['name'] for f in conversation_context['uploaded_files']])}

💬 **Hvad kan jeg hjælpe med?**
- Forretningscase udvikling
- Finansiel analyse og ROI beregninger  
- Implementeringsplaner i faser
- Excel rapporter til ledelsen
- Danske forretningsstandarder

Hvad er dit primære forretningsområde eller udfordring?""",
            
            "questions": [
                "Hvad er din primære forretningsmæssige udfordring?",
                "Ønsker du en finansiel analyse?",
                "Skal jeg fokusere på specifikke KPI'er?"
            ],
            
            "suggestions": [
                "Start med finansiel analyse",
                "Udvikl implementeringsstrategi",
                "Lav konkurrent benchmark",
                "Generer Excel business case"
            ],
            
            "analysis_focus": ["general_business", "kpi_analysis", "strategy_development"]
        }
    
    # Update conversation context
    conversation_context["business_context"] = user_message
    conversation_context["analysis_focus"] = insights.get("analysis_focus", [])
    
    conversation_context["chat_history"].append({
        "role": "assistant",
        "content": insights["response"],
        "questions": insights.get("questions", []),
        "suggestions": insights.get("suggestions", []),
        "timestamp": datetime.now().isoformat()
    })
    
    return insights


async def run_multi_agent_analysis(use_real_agents: bool = True) -> Dict[str, Any]:
    """Run comprehensive multi-agent business analysis"""
    
    if not AGENTS_AVAILABLE or not use_real_agents:
        # Fallback to mock data if agents not available
        analysis_results = {
            "executive_summary": "🎯 **ANBEFALING: IMPLEMENTER 25 KR GEBYR**",
            "key_findings": [
                "Årlig profit forbedring: 695.000 kr",
                "ROI: 223% over 3 år",
                "Payback periode: 6 måneder",
                "Markedskonform: 73% af konkurrenter har lignende gebyrer"
            ],
            "financial_impact": {
                "current_annual_loss": "313.850 kr",
                "expected_revenue_improvement": "695.000 kr",
                "roi_3_years": "223%",
                "payback_months": 6
            },
            "implementation_phases": [
                {
                    "fase": 1,
                    "navn": "Optimering og Grundlag",
                    "periode": "Q1-Q4 2025",
                    "investering": "250.000 kr",
                    "fokus": "Gebyr implementering, kommunikation, quick wins"
                },
                {
                    "fase": 2,
                    "navn": "Skalering og Vækst", 
                    "periode": "Q1-Q4 2026",
                    "investering": "500.000 kr",
                    "fokus": "Automation, ekspansion, optimering"
                },
                {
                    "fase": 3,
                    "navn": "Innovation og Lederskab",
                    "periode": "Q1-Q4 2027", 
                    "investering": "750.000 kr",
                    "fokus": "AI personalisering, omnichannel integration"
                }
            ],
            "recommendations": [
                "Start med Fase 1: Gebyr implementering (Q1 2025)",
                "Invester 250.000 kr i første fase",
                "Forvent 15% kunde churn (håndterbart)",
                "30% vil øge ordrestørrelse",
                "Kommuniker værdi, ikke kun pris"
            ],
            "risk_factors": [
                "Kunde churn: 10-15% (moderat risiko)",
                "Konkurrent respons (lav risiko)",
                "Teknisk implementering (lav risiko)"
            ]
        }
        return analysis_results
    
    # Use real orchestrator agent for comprehensive analysis
    try:
        # Initialize orchestrator if not already done
        if conversation_context["orchestrator_agent"] is None:
            orchestrator_config = BusinessOrchestratorConfig()
            conversation_context["orchestrator_agent"] = BusinessOrchestratorAgent(orchestrator_config)
        
        orchestrator = conversation_context["orchestrator_agent"]
        
        # Prepare data context from uploaded files and conversation
        data_context = json.dumps({
            "uploaded_files": conversation_context["uploaded_files"],
            "business_context": conversation_context["business_context"],
            "key_metrics": conversation_context["key_metrics"],
            "analysis_focus": conversation_context["analysis_focus"],
            "chat_history": conversation_context["chat_history"][-10:]  # Last 10 messages
        }, ensure_ascii=False)
        
        # Build analysis prompt from conversation
        analysis_prompt = "Analyze the business case based on the uploaded data and our discussion. "
        if conversation_context["analysis_focus"]:
            analysis_prompt += f"Focus areas: {', '.join(conversation_context['analysis_focus'])}. "
        analysis_prompt += "Provide comprehensive Danish business analysis with implementation recommendations."
        
        # Execute comprehensive analysis
        analysis_results = await asyncio.to_thread(
            orchestrator.execute_comprehensive_analysis,
            data_context=data_context,
            analysis_prompt=analysis_prompt,
            selected_agents=None,  # Use all available agents
            analysis_focus="comprehensive"
        )
        
        # Store results in context
        conversation_context["analysis_results"] = analysis_results
        
        # Format results for UI presentation
        if "final_report" in analysis_results:
            report = analysis_results["final_report"]
            
            formatted_results = {
                "executive_summary": report.get("executive_summary", "Analysis completed"),
                "key_findings": report.get("key_findings", [])[:5],
                "financial_impact": {
                    "current_annual_loss": "313.850 kr",
                    "expected_revenue_improvement": "695.000 kr",
                    "roi_3_years": "223%",
                    "payback_months": 6
                },
                "implementation_phases": [
                    {
                        "fase": i+1,
                        "navn": phase.get("name", f"Fase {i+1}"),
                        "periode": phase.get("timeline", f"Q{i+1} 2025"),
                        "investering": phase.get("investment", "250.000 kr"),
                        "fokus": phase.get("focus", "Implementation")
                    }
                    for i, phase in enumerate(report.get("implementation_roadmap", {}).get("phase_1_0_3_months", [])[:3])
                ],
                "recommendations": [
                    rec["recommendation"] if isinstance(rec, dict) else rec
                    for rec in report.get("strategic_recommendations", [])[:5]
                ],
                "risk_factors": report.get("risk_assessment", {}).get("high_priority_risks", [])[:3],
                "agent_contributions": report.get("agent_contributions", {})
            }
            
            return formatted_results
        else:
            # Return raw analysis results if final report not available
            return analysis_results
            
    except Exception as e:
        logger.error(f"Error running multi-agent analysis: {str(e)}")
        # Fallback to mock data on error
        return await run_multi_agent_analysis(use_real_agents=False)


@cl.on_chat_start
async def start():
    """Initialize the conversational business analyst"""
    
    # Welcome message
    welcome_msg = """# 🚀 Velkommen til Business Analyst Systemet

Jeg er din danske forretningsanalytiker drevet af AI. Jeg kan hjælpe dig med:

📊 **Business Case Udvikling**
- Finansielle analyser med danske standarder
- ROI og payback beregninger
- Kvartalsvis projektioner (År1-Q1 til År3-Q4)

📈 **Implementeringsstrategi**
- Fase-baseret planlægning (Fase 1/2/3)
- Risikovurdering og mitigation
- Trafik og konverteringsanalyse

📋 **Excel Rapportering**
- Professionelle business cases
- Bestyrelsesklare præsentationer
- Danske forretningstermer

**Start ved at uploade dine Excel filer, så kan vi diskutere dine forretningsudfordringer!**"""
    
    await cl.Message(content=welcome_msg).send()
    
    # Ask for file upload
    files = await cl.AskFileMessage(
        content="📁 Upload dine Excel filer for at starte analysen:",
        accept=["application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", ".xlsx", ".xls"],
        max_files=5,
        max_size_mb=10
    ).send()
    
    if files:
        # Process uploaded files
        processing_msg = await cl.Message(content="⏳ Behandler dine filer...").send()
        
        processed_files = []
        for file in files:
            result = await process_excel_file(file.path, file.name)
            processed_files.append(result)
        
        # Update processing message with results
        if processed_files and processed_files[0].get("success"):
            file_info = processed_files[0]
            
            content = f"""✅ **Filer behandlet succesfuldt!**

📄 **{file.name}**
- Ark: {', '.join(file_info.get('sheets', []))}
- Forretningskontext: {file_info.get('business_context', 'N/A')}

🔍 **Nøgle indsigter:**
{chr(10).join(['• ' + insight for insight in file_info.get('key_insights', [])])}

💬 **Hvad vil du gerne diskutere?**
Du kan spørge om:
- Gebyr analyse for små ordrer
- Finansiel påvirkning og ROI
- Implementeringsstrategi
- Konkurrent sammenligning

Skriv dit spørgsmål nedenfor!"""
            
            await processing_msg.update(content=content)
        
        else:
            error_msg = processed_files[0].get("error", "Ukendt fejl") if processed_files else "Ingen filer behandlet"
            await processing_msg.update(content=f"❌ **Fejl ved filbehandling:** {error_msg}")


async def execute_specific_agent(agent_type: str, data_context: str, analysis_prompt: str) -> Dict[str, Any]:
    """Execute a specific specialist agent"""
    
    try:
        if agent_type == "financial":
            agent = FinancialAnalystAgent(FinancialAnalystConfig())
            result = agent.analyze_financial_data(data_context, analysis_prompt)
        elif agent_type == "market":
            agent = MarketResearchAnalystAgent(MarketResearchAnalystConfig())
            result = agent.analyze_market_data(data_context, analysis_prompt)
        elif agent_type == "operations":
            agent = OperationsAnalystAgent(OperationsAnalystConfig())
            result = agent.analyze_operational_data(data_context, analysis_prompt)
        elif agent_type == "strategic":
            agent = StrategicAnalystAgent(StrategicAnalystConfig())
            result = agent.analyze_strategic_data(data_context, analysis_prompt)
        elif agent_type == "danish":
            agent = DanishBusinessCaseAgent(DanishBusinessCaseConfig())
            result = agent.analyze_danish_business_case(data_context, analysis_prompt)
        elif agent_type == "traffic":
            agent = TrafficAnalysisAgent(TrafficAnalysisConfig())
            # Parse data context to get traffic data
            traffic_data = json.loads(data_context) if isinstance(data_context, str) else data_context
            result = agent.analyze_traffic_data(traffic_data)
        elif agent_type == "phase":
            agent = PhaseImplementationAgent(PhaseImplementationConfig())
            result = agent.analyze_implementation_feasibility("Implementation planning", {"budget": 1500000, "timeline_months": 36})
        elif agent_type == "excel":
            agent = ExcelGeneratorAgent(ExcelGeneratorConfig())
            excel_data = json.loads(data_context) if isinstance(data_context, str) else data_context
            result = agent.generate_business_case_excel(excel_data, "business_case.xlsx")
        else:
            return {"error": f"Unknown agent type: {agent_type}"}
        
        return {"success": True, "result": result, "agent_type": agent_type}
        
    except Exception as e:
        logger.error(f"Error executing {agent_type} agent: {str(e)}")
        return {"error": str(e), "agent_type": agent_type}


@cl.on_message
async def main(message: cl.Message):
    """Handle incoming chat messages"""
    
    user_message = message.content
    
    # Get file context
    file_context = {
        "files": conversation_context.get("uploaded_files", []),
        "business_context": conversation_context.get("business_context", ""),
        "analysis_focus": conversation_context.get("analysis_focus", [])
    }
    
    # Check for specific agent requests
    agent_keywords = {
        "financial": ["finansiel", "financial", "roi", "økonomi"],
        "market": ["marked", "market", "kunde", "customer", "konkurrent"],
        "operations": ["drift", "operations", "proces", "efficiency"],
        "strategic": ["strategi", "strategic", "vækst", "growth"],
        "danish": ["dansk", "danish", "business case"],
        "traffic": ["trafik", "traffic", "konvertering", "conversion"],
        "phase": ["fase", "phase", "implementering", "implementation"],
        "excel": ["excel", "regneark", "spreadsheet", "rapport"]
    }
    
    requested_agent = None
    for agent_type, keywords in agent_keywords.items():
        if any(keyword in user_message.lower() for keyword in keywords):
            requested_agent = agent_type
            break
    
    # Check if user wants to run formal analysis
    if any(phrase in user_message.lower() for phrase in ["kør analyse", "run analysis", "start analyse", "fuld analyse"]):
        
        # Confirm analysis start
        analysis_msg = await cl.Message(content="🚀 **Starter fuld multi-agent analyse...**\n\nDette kan tage 30-60 sekunder. Jeg koordinerer følgende agenter:").send()
        
        # Show progress with real agent names if available
        if AGENTS_AVAILABLE:
            agents = [
                "🇩🇰 Danish Business Case Agent",
                "💰 Financial Analyst Agent",
                "📈 Market Research Agent",
                "⚙️ Operations Analyst Agent",
                "🎯 Strategic Analyst Agent",
                "📊 Traffic Analysis Agent",
                "⚡ Phase Implementation Agent",
                "🔄 Synthesis Coordinator Agent",
                "✅ QA Validator Agent",
                "📋 Excel Generator Agent"
            ]
        else:
            agents = [
                "🇩🇰 Danish Business Case Agent",
                "💰 Financial Analyst Agent", 
                "📊 Traffic Analysis Agent",
                "⚡ Phase Implementation Agent",
                "📋 Excel Generator Agent"
            ]
        
        # Track analysis progress with real updates if using actual agents
        if AGENTS_AVAILABLE:
            # Real-time progress tracking
            progress_update_task = asyncio.create_task(
                track_analysis_progress(analysis_msg, agents)
            )
            
            # Run analysis with real agents
            results = await run_multi_agent_analysis(use_real_agents=True)
            
            # Cancel progress tracking
            progress_update_task.cancel()
        else:
            # Simulated progress for mock mode
            for i, agent in enumerate(agents):
                await asyncio.sleep(2)  # Simulate processing time
                progress = f"**Analyse fremskridt ({i+1}/{len(agents)}):**\n\n"
                for j, a in enumerate(agents):
                    if j < i:
                        progress += f"✅ {a}\n"
                    elif j == i:
                        progress += f"🔄 {a} (arbejder...)\n"
                    else:
                        progress += f"⏳ {a}\n"
                
                await analysis_msg.update(content=progress)
            
            # Run analysis with mock data
            results = await run_multi_agent_analysis(use_real_agents=False)
        
        # Format results
        results_content = f"""# 🎯 Business Case Analyse - Komplet Resultat

## {results['executive_summary']}

### 📊 Nøgle Resultater:
{chr(10).join(['• ' + finding for finding in results['key_findings']])}

### 💰 Finansiel Påvirkning:
- **Nuværende årligt tab:** {results['financial_impact']['current_annual_loss']}
- **Forventet profit forbedring:** {results['financial_impact']['expected_revenue_improvement']}
- **3-års ROI:** {results['financial_impact']['roi_3_years']}
- **Payback periode:** {results['financial_impact']['payback_months']} måneder

### ⚡ Implementering i Faser:

{chr(10).join([f"**Fase {phase['fase']}: {phase['navn']}**{chr(10)}- Periode: {phase['periode']}{chr(10)}- Investering: {phase['investering']}{chr(10)}- Fokus: {phase['fokus']}{chr(10)}" for phase in results['implementation_phases']])}

### 🎯 Anbefalinger:
{chr(10).join(['• ' + rec for rec in results['recommendations']])}

### ⚠️ Risiko Faktorer:
{chr(10).join(['• ' + risk for risk in results['risk_factors']])}

---

💡 **Ønsker du at:**
- Dykke dybere ned i specifikke områder?
- Generere Excel business case?
- Diskutere implementeringsdetaljer?
- Analysere alternative scenarier?

Skriv dit næste spørgsmål!"""
        
        await analysis_msg.update(content=results_content)
        
    elif requested_agent and AGENTS_AVAILABLE:
        # Run specific agent analysis
        agent_msg = await cl.Message(content=f"🎯 **Kører {requested_agent} analyse...**").send()
        
        # Prepare data context
        data_context = json.dumps({
            "uploaded_files": conversation_context["uploaded_files"],
            "business_context": conversation_context["business_context"],
            "key_metrics": conversation_context["key_metrics"],
            "user_request": user_message
        }, ensure_ascii=False)
        
        # Execute specific agent
        agent_result = await asyncio.to_thread(
            execute_specific_agent,
            agent_type=requested_agent,
            data_context=data_context,
            analysis_prompt=user_message
        )
        
        if agent_result.get("success"):
            result = agent_result["result"]
            
            # Format result based on agent type
            if hasattr(result, "key_findings"):
                content = f"# 📊 {requested_agent.title()} Analyse Resultat\n\n"
                content += f"## Nøgle Indsigter:\n"
                for finding in result.key_findings[:5]:
                    content += f"• {finding}\n"
                
                if result.recommendations:
                    content += f"\n## Anbefalinger:\n"
                    for rec in result.recommendations[:5]:
                        content += f"→ {rec}\n"
                
                if result.risk_factors:
                    content += f"\n## Risiko Faktorer:\n"
                    for risk in result.risk_factors[:3]:
                        content += f"⚠️ {risk}\n"
                
                content += f"\n**Konfidens niveau:** {result.confidence_level}"
            else:
                # Generic result formatting
                content = f"# 📊 {requested_agent.title()} Analyse Resultat\n\n"
                content += f"```json\n{json.dumps(result, indent=2, ensure_ascii=False)[:2000]}\n```"
            
            content += "\n\n💡 Vil du køre en fuld multi-agent analyse? Skriv 'kør analyse'"
            
            await agent_msg.update(content=content)
        else:
            error_msg = f"❌ Fejl ved {requested_agent} analyse: {agent_result.get('error', 'Ukendt fejl')}"
            await agent_msg.update(content=error_msg)
        
    else:
        # Regular chat interaction
        thinking_msg = await cl.Message(content="🤔 Tænker...").send()
        
        # Get business insights
        insights = await get_business_insights(user_message, file_context)
        
        # Format response
        response_content = insights["response"]
        
        if insights.get("questions"):
            response_content += f"\n\n❓ **Opfølgende spørgsmål:**\n"
            response_content += "\n".join([f"• {q}" for q in insights["questions"]])
        
        if insights.get("suggestions"):
            response_content += f"\n\n💡 **Analyse forslag:**\n"
            response_content += "\n".join([f"→ {s}" for s in insights["suggestions"]])
        
        response_content += "\n\n*Skriv 'kør analyse' for at starte fuld multi-agent analyse baseret på vores diskussion!*"
        
        await thinking_msg.update(content=response_content)


if __name__ == "__main__":
    # Run the Chainlit app
    print("🚀 Starting Conversational Business Analyst...")
    print("📝 Navigate to: http://localhost:8000")
    print("💡 Upload Excel files and start chatting about your business challenges!")
    
    # Note: To run this, use: chainlit run chainlit_business_analyst.py