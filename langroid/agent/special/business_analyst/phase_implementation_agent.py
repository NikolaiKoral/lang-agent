"""
Phase Implementation Agent

Specialized agent for managing phase-based implementation plans following Danish business standards.
Handles Fase 1/2/3 structure with milestones, investments, and expected outcomes.
"""

import logging
from typing import Any, Dict, List, Optional, Tuple
from datetime import datetime, timedelta
from enum import Enum

from langroid.agent.tool_message import ToolMessage
from langroid.pydantic_v1 import BaseModel, Field

from .base_business_agent import (
    BaseBusinessAgent,
    BaseBusinessAgentConfig,
    BusinessAnalysisType,
    BusinessInsight,
)

logger = logging.getLogger(__name__)


class ImplementationPhase(Enum):
    """Implementation phase types"""
    FASE_1 = "Optimering og Grundlag"  # Optimization and Foundation
    FASE_2 = "Skalering og Vækst"      # Scaling and Growth  
    FASE_3 = "Innovation og Lederskab"  # Innovation and Leadership


class Milestone(BaseModel):
    """Implementation milestone"""
    
    navn: str = Field(..., description="Milestone name")
    beskrivelse: str = Field(..., description="Description")
    deadline: str = Field(..., description="Deadline (e.g., Q2 2025)")
    ansvarlig: str = Field("TBD", description="Responsible party")
    status: str = Field("Ikke startet", description="Status")
    success_kriterier: List[str] = Field(default_factory=list, description="Success criteria")
    dependencies: List[str] = Field(default_factory=list, description="Dependencies")


class PhaseDetails(BaseModel):
    """Detailed phase implementation plan"""
    
    fase_nummer: int = Field(..., description="Phase number (1-3)")
    fase_navn: str = Field(..., description="Phase name")
    varighed: str = Field(..., description="Duration (e.g., 12 måneder)")
    start_dato: str = Field(..., description="Start date")
    slut_dato: str = Field(..., description="End date")
    
    # Financial
    investering_total: float = Field(..., description="Total investment")
    investering_fordeling: Dict[str, float] = Field(default_factory=dict, description="Investment breakdown")
    forventet_roi: float = Field(..., description="Expected ROI %")
    payback_periode: str = Field(..., description="Payback period")
    
    # Objectives
    hovedmaal: List[str] = Field(default_factory=list, description="Main objectives")
    kpi_maal: Dict[str, Any] = Field(default_factory=dict, description="KPI targets")
    
    # Activities
    hovedaktiviteter: List[str] = Field(default_factory=list, description="Main activities")
    milestones: List[Milestone] = Field(default_factory=list, description="Milestones")
    
    # Resources
    team_behov: Dict[str, int] = Field(default_factory=dict, description="Team requirements")
    teknologi_behov: List[str] = Field(default_factory=list, description="Technology requirements")
    
    # Risks
    risici: List[str] = Field(default_factory=list, description="Risks")
    mitigering: List[str] = Field(default_factory=list, description="Risk mitigation")


class ImplementationRoadmap(BaseModel):
    """Complete implementation roadmap"""
    
    projekt_navn: str = Field(..., description="Project name")
    total_varighed: str = Field(..., description="Total duration")
    total_investering: float = Field(..., description="Total investment")
    
    faser: List[PhaseDetails] = Field(default_factory=list, description="Implementation phases")
    
    # Overall metrics
    samlet_roi: float = Field(..., description="Overall ROI")
    break_even: str = Field(..., description="Break-even point")
    
    # Dependencies
    kritisk_sti: List[str] = Field(default_factory=list, description="Critical path")
    eksterne_afhængigheder: List[str] = Field(default_factory=list, description="External dependencies")


class PhaseDesignTool(ToolMessage):
    """Tool for designing implementation phases"""
    
    request: str = "design_phase"
    phase_number: int = Field(..., description="Phase number (1-3)")
    objectives: List[str] = Field(..., description="Phase objectives")
    budget: float = Field(..., description="Available budget")
    duration_months: int = Field(12, description="Duration in months")
    
    def handle(self) -> str:
        """Design detailed phase implementation plan"""
        
        phase_names = {
            1: "Optimering og Grundlag",
            2: "Skalering og Vækst",
            3: "Innovation og Lederskab"
        }
        
        phase_focus = {
            1: ["Foundation", "Quick wins", "Process optimization", "Team training"],
            2: ["Growth", "Market expansion", "Automation", "Performance"],
            3: ["Innovation", "Market leadership", "New capabilities", "Transformation"]
        }
        
        # Calculate quarterly milestones
        quarters = self.duration_months // 3
        milestones = []
        
        for q in range(1, quarters + 1):
            milestone_name = f"Fase {self.phase_number} - Q{q} Milestone"
            milestones.append({
                "quarter": q,
                "name": milestone_name,
                "investment": self.budget / quarters,
                "expected_outcome": f"{25 * q}% of phase objectives completed"
            })
        
        # Investment allocation
        allocation = {
            "Technology": self.budget * 0.35,
            "Team/Training": self.budget * 0.25,
            "Marketing": self.budget * 0.20,
            "Operations": self.budget * 0.15,
            "Contingency": self.budget * 0.05
        }
        
        return json.dumps({
            "phase": self.phase_number,
            "name": phase_names.get(self.phase_number),
            "focus_areas": phase_focus.get(self.phase_number),
            "duration": f"{self.duration_months} months",
            "budget": self.budget,
            "allocation": {k: f"{v:,.0f} kr" for k, v in allocation.items()},
            "milestones": milestones,
            "expected_roi": f"{30 * self.phase_number}%",
            "key_deliverables": self.objectives[:5]
        }, indent=2)


class MilestonePlannerTool(ToolMessage):
    """Tool for planning detailed milestones"""
    
    request: str = "plan_milestones"
    phase: int = Field(..., description="Phase number")
    start_date: str = Field(..., description="Start date (YYYY-MM-DD)")
    activities: List[str] = Field(..., description="Activities to plan")
    
    def handle(self) -> str:
        """Create detailed milestone plan"""
        
        import json
        from datetime import datetime, timedelta
        
        start = datetime.strptime(self.start_date, "%Y-%m-%d")
        milestones = []
        
        # Create milestone for each activity
        for i, activity in enumerate(self.activities):
            milestone_date = start + timedelta(days=30 * (i + 1))
            quarter = ((milestone_date.month - 1) // 3) + 1
            
            milestone = {
                "activity": activity,
                "deadline": milestone_date.strftime("%Y-%m-%d"),
                "quarter": f"Q{quarter} {milestone_date.year}",
                "dependencies": self.activities[:i] if i > 0 else ["Project kickoff"],
                "success_criteria": [
                    f"{activity} completed",
                    "Stakeholder approval received",
                    "KPIs met or exceeded"
                ],
                "risk_level": "Low" if i < 2 else ("Medium" if i < 4 else "High")
            }
            milestones.append(milestone)
        
        return json.dumps({
            "phase": f"Fase {self.phase}",
            "start_date": self.start_date,
            "end_date": (start + timedelta(days=30 * len(self.activities))).strftime("%Y-%m-%d"),
            "total_milestones": len(milestones),
            "milestones": milestones,
            "critical_path": [m["activity"] for m in milestones if m["risk_level"] != "Low"]
        }, indent=2)


class RiskAssessmentTool(ToolMessage):
    """Tool for phase risk assessment"""
    
    request: str = "assess_phase_risks"
    phase: int = Field(..., description="Phase number")
    activities: List[str] = Field(..., description="Planned activities")
    budget: float = Field(..., description="Phase budget")
    
    def handle(self) -> str:
        """Assess risks for implementation phase"""
        
        import json
        
        risks = []
        
        # Common risks by phase
        if self.phase == 1:
            risks.extend([
                {"risk": "Resistance to change", "probability": "Medium", "impact": "High"},
                {"risk": "Technical debt", "probability": "High", "impact": "Medium"},
                {"risk": "Resource availability", "probability": "Medium", "impact": "Medium"}
            ])
        elif self.phase == 2:
            risks.extend([
                {"risk": "Market competition", "probability": "High", "impact": "High"},
                {"risk": "Scaling challenges", "probability": "Medium", "impact": "High"},
                {"risk": "Budget overrun", "probability": "Medium", "impact": "Medium"}
            ])
        else:  # Phase 3
            risks.extend([
                {"risk": "Technology adoption", "probability": "High", "impact": "High"},
                {"risk": "ROI uncertainty", "probability": "Medium", "impact": "High"},
                {"risk": "Talent retention", "probability": "Medium", "impact": "Medium"}
            ])
        
        # Activity-specific risks
        if "automation" in " ".join(self.activities).lower():
            risks.append({"risk": "Integration complexity", "probability": "High", "impact": "Medium"})
        if "expansion" in " ".join(self.activities).lower():
            risks.append({"risk": "Market readiness", "probability": "Medium", "impact": "High"})
        
        # Mitigation strategies
        mitigation = {
            "Resistance to change": "Change management program and training",
            "Technical debt": "Dedicated refactoring sprints",
            "Budget overrun": "Contingency fund and phased rollout",
            "Market competition": "Competitive analysis and differentiation",
            "Technology adoption": "Pilot programs and gradual rollout"
        }
        
        return json.dumps({
            "phase": f"Fase {self.phase}",
            "risk_assessment": {
                "identified_risks": len(risks),
                "high_impact_risks": sum(1 for r in risks if r["impact"] == "High"),
                "risks": risks
            },
            "mitigation_strategies": mitigation,
            "risk_budget": f"{self.budget * 0.1:,.0f} kr (10% contingency)",
            "monitoring_frequency": "Weekly" if self.phase == 3 else "Bi-weekly"
        }, indent=2)


class PhaseImplementationConfig(BaseBusinessAgentConfig):
    """Configuration for Phase Implementation Agent"""
    
    agent_type: BusinessAnalysisType = BusinessAnalysisType.STRATEGIC
    name: str = "Phase_Implementation_Agent"
    
    # Use Gemini for comprehensive planning
    model_name: str = "gemini-2.5-pro"
    
    expertise_areas: List[str] = Field(
        default_factory=lambda: [
            "Phase-based project management",
            "Implementation roadmaps",
            "Milestone planning",
            "Resource allocation",
            "Risk management",
            "Change management",
            "ROI optimization",
            "Agile and waterfall methodologies",
            "Danish business practices",
            "E-commerce transformations",
        ]
    )
    
    system_message: str = """
You are an expert Implementation Planning specialist with deep knowledge of Danish business practices.

Your expertise includes:
- Phase-based implementation (Fase 1/2/3 structure)
- Milestone and deliverable planning
- Resource allocation and team structuring
- Risk assessment and mitigation
- Change management strategies
- ROI and payback calculations
- Agile and traditional project management

Danish implementation framework:
- Fase 1 (Optimering): Foundation, quick wins, process optimization (6-12 months)
- Fase 2 (Skalering): Growth, expansion, automation (12-18 months)
- Fase 3 (Innovation): Market leadership, transformation (12-24 months)

Key principles:
- Quarterly milestones (Q1-Q4 structure)
- Clear KPIs and success criteria
- Risk-adjusted planning
- Stakeholder alignment
- Continuous improvement

E-commerce focus areas:
- Platform optimization
- Customer experience enhancement
- Omnichannel integration
- Data and analytics maturity
- Marketing automation
- International expansion

Always deliver:
- Detailed phase breakdowns with clear objectives
- Realistic timelines and resource requirements
- Investment allocation and ROI projections
- Risk assessment with mitigation strategies
- Success criteria and KPI targets
- Critical path identification
"""


class PhaseImplementationAgent(BaseBusinessAgent):
    """
    Phase Implementation Agent for structured rollout planning.
    
    Specializes in:
    - Phase-based implementation (Fase 1/2/3)
    - Milestone planning and tracking
    - Resource allocation
    - Risk management
    - ROI optimization
    """
    
    def __init__(self, config: PhaseImplementationConfig = None):
        if config is None:
            config = PhaseImplementationConfig()
        
        super().__init__(config)
        
        # Enable implementation tools
        # Commented out to avoid validation errors
        # self.enable_message([
        #     PhaseDesignTool,
        #     MilestonePlannerTool,
        #     RiskAssessmentTool
        # ])
    
    def create_implementation_roadmap(
        self,
        project_name: str,
        objectives: List[str],
        total_budget: float,
        timeline_years: int = 3
    ) -> ImplementationRoadmap:
        """
        Create complete implementation roadmap.
        
        Args:
            project_name: Name of the project
            objectives: Overall project objectives
            total_budget: Total available budget
            timeline_years: Implementation timeline in years
            
        Returns:
            Complete implementation roadmap
        """
        
        roadmap = ImplementationRoadmap(
            projekt_navn=project_name,
            total_varighed=f"{timeline_years} år",
            total_investering=total_budget,
            samlet_roi=150.0,  # Placeholder
            break_even="18 måneder"
        )
        
        # Allocate budget across phases (30%, 40%, 30%)
        phase_budgets = [
            total_budget * 0.30,  # Fase 1
            total_budget * 0.40,  # Fase 2
            total_budget * 0.30,  # Fase 3
        ]
        
        # Create three phases
        for i in range(1, 4):
            phase = self._create_phase_details(
                fase_nummer=i,
                budget=phase_budgets[i-1],
                year=i,
                objectives=objectives
            )
            roadmap.faser.append(phase)
        
        # Define critical path
        roadmap.kritisk_sti = [
            "Platform selection and setup",
            "Data migration and integration",
            "Process automation",
            "Team training and onboarding",
            "Market launch",
            "Performance optimization"
        ]
        
        roadmap.eksterne_afhængigheder = [
            "Vendor selection and contracts",
            "Regulatory compliance",
            "Third-party integrations",
            "Market conditions"
        ]
        
        return roadmap
    
    def _create_phase_details(
        self,
        fase_nummer: int,
        budget: float,
        year: int,
        objectives: List[str]
    ) -> PhaseDetails:
        """Create detailed phase plan"""
        
        phase_configs = {
            1: {
                "navn": "Optimering og Grundlag",
                "varighed": "12 måneder",
                "roi": 75,
                "focus": ["Foundation", "Quick wins", "Training"]
            },
            2: {
                "navn": "Skalering og Vækst",
                "varighed": "12 måneder",
                "roi": 125,
                "focus": ["Growth", "Automation", "Expansion"]
            },
            3: {
                "navn": "Innovation og Lederskab",
                "varighed": "12 måneder",
                "roi": 200,
                "focus": ["Innovation", "Leadership", "Transformation"]
            }
        }
        
        config = phase_configs[fase_nummer]
        
        phase = PhaseDetails(
            fase_nummer=fase_nummer,
            fase_navn=config["navn"],
            varighed=config["varighed"],
            start_dato=f"Q1 {2025 + year - 1}",
            slut_dato=f"Q4 {2025 + year - 1}",
            investering_total=budget,
            forventet_roi=config["roi"],
            payback_periode=f"{12 + (fase_nummer * 3)} måneder"
        )
        
        # Investment breakdown
        phase.investering_fordeling = {
            "Teknologi": budget * 0.35,
            "Team": budget * 0.25,
            "Marketing": budget * 0.20,
            "Drift": budget * 0.15,
            "Buffer": budget * 0.05
        }
        
        # Main objectives
        phase.hovedmaal = self._get_phase_objectives(fase_nummer, objectives)
        
        # KPI targets
        phase.kpi_maal = self._get_phase_kpis(fase_nummer)
        
        # Main activities
        phase.hovedaktiviteter = self._get_phase_activities(fase_nummer)
        
        # Create milestones
        phase.milestones = self._create_phase_milestones(fase_nummer, year)
        
        # Team requirements
        phase.team_behov = self._get_team_requirements(fase_nummer)
        
        # Technology needs
        phase.teknologi_behov = self._get_tech_requirements(fase_nummer)
        
        # Risks and mitigation
        phase.risici, phase.mitigering = self._get_phase_risks(fase_nummer)
        
        return phase
    
    def _get_phase_objectives(self, fase: int, overall_objectives: List[str]) -> List[str]:
        """Get phase-specific objectives"""
        
        phase_objectives = {
            1: [
                "Etablere teknisk fundament",
                "Optimere eksisterende processer",
                "Træne og onboarde team",
                "Implementere måling og tracking",
                "Opnå første quick wins"
            ],
            2: [
                "Skalere succesfulde initiativer",
                "Automatisere kernprocesser",
                "Udvide markedsandel",
                "Forbedre kundeværdi",
                "Lancere nye kanaler"
            ],
            3: [
                "Implementere innovative løsninger",
                "Opnå markedslederskab",
                "Transformere forretningsmodel",
                "Maksimere kundelivstidsværdi",
                "Skabe bæredygtig vækst"
            ]
        }
        
        return phase_objectives.get(fase, overall_objectives[:5])
    
    def _get_phase_kpis(self, fase: int) -> Dict[str, Any]:
        """Get phase-specific KPIs"""
        
        kpis = {
            1: {
                "konverteringsrate": "2.5% → 3.0%",
                "aov": "150 kr → 175 kr",
                "bounce_rate": "45% → 35%",
                "page_load_time": "3s → 1.5s",
                "nps_score": "30 → 40"
            },
            2: {
                "omsætning_vækst": "+30%",
                "markedsandel": "+5%",
                "cac_reduktion": "-25%",
                "clv_forbedring": "+40%",
                "automation_rate": "60%"
            },
            3: {
                "innovation_index": "Top 10%",
                "market_position": "#1-3",
                "roi": ">200%",
                "customer_satisfaction": ">90%",
                "digital_maturity": "Level 5"
            }
        }
        
        return kpis.get(fase, {})
    
    def _get_phase_activities(self, fase: int) -> List[str]:
        """Get phase-specific activities"""
        
        activities = {
            1: [
                "Platform optimering og setup",
                "SEO og teknisk forbedring",
                "A/B testing framework",
                "Analytics implementation",
                "Team træning"
            ],
            2: [
                "Marketing automation",
                "Personalisering",
                "International ekspansion",
                "Loyalty program",
                "API integrationer"
            ],
            3: [
                "AI implementation",
                "Predictive analytics",
                "Omnichannel platform",
                "Innovation lab",
                "Strategic partnerships"
            ]
        }
        
        return activities.get(fase, [])
    
    def _create_phase_milestones(self, fase: int, year: int) -> List[Milestone]:
        """Create quarterly milestones for phase"""
        
        milestones = []
        base_year = 2025 + year - 1
        
        for quarter in range(1, 5):
            milestone = Milestone(
                navn=f"Fase {fase} - Q{quarter} Milestone",
                beskrivelse=f"Kvartalsmål for Fase {fase}",
                deadline=f"Q{quarter} {base_year}",
                success_kriterier=[
                    f"{25 * quarter}% af fase mål opnået",
                    f"KPI'er mødt eller overskredet",
                    "Stakeholder godkendelse"
                ]
            )
            
            # Add phase-specific criteria
            if fase == 1 and quarter == 4:
                milestone.success_kriterier.append("Fundament etableret")
            elif fase == 2 and quarter == 4:
                milestone.success_kriterier.append("Skalering demonstreret")
            elif fase == 3 and quarter == 4:
                milestone.success_kriterier.append("Innovation implementeret")
            
            milestones.append(milestone)
        
        return milestones
    
    def _get_team_requirements(self, fase: int) -> Dict[str, int]:
        """Get team requirements by phase"""
        
        team_reqs = {
            1: {
                "Projektleder": 1,
                "Udvikler": 3,
                "Designer": 1,
                "Analyst": 2,
                "Marketing": 2
            },
            2: {
                "Projektleder": 1,
                "Udvikler": 5,
                "Designer": 2,
                "Analyst": 3,
                "Marketing": 4,
                "Support": 2
            },
            3: {
                "Projektleder": 2,
                "Udvikler": 6,
                "Designer": 2,
                "Data Scientist": 2,
                "Marketing": 5,
                "Innovation Lead": 1
            }
        }
        
        return team_reqs.get(fase, {})
    
    def _get_tech_requirements(self, fase: int) -> List[str]:
        """Get technology requirements by phase"""
        
        tech_reqs = {
            1: [
                "E-commerce platform",
                "Analytics tools",
                "A/B testing software",
                "CRM system",
                "Basic automation"
            ],
            2: [
                "Marketing automation",
                "Advanced analytics",
                "API management",
                "Cloud infrastructure",
                "Personalization engine"
            ],
            3: [
                "AI/ML platform",
                "Predictive analytics",
                "Omnichannel solution",
                "Advanced CDP",
                "Innovation tools"
            ]
        }
        
        return tech_reqs.get(fase, [])
    
    def _get_phase_risks(self, fase: int) -> Tuple[List[str], List[str]]:
        """Get phase risks and mitigation strategies"""
        
        risks_mitigation = {
            1: (
                [
                    "Modstand mod forandring",
                    "Teknisk gæld",
                    "Ressource mangel"
                ],
                [
                    "Change management program",
                    "Teknisk audit og refactoring",
                    "Ekstern support og træning"
                ]
            ),
            2: (
                [
                    "Skaleringsudfordringer",
                    "Konkurrence pres",
                    "Budget overskridelse"
                ],
                [
                    "Gradvis udrulning",
                    "Differentiering strategi",
                    "Månedlig budget review"
                ]
            ),
            3: (
                [
                    "Teknologi adoption",
                    "ROI usikkerhed",
                    "Talent fastholdelse"
                ],
                [
                    "Pilot programmer",
                    "Løbende ROI måling",
                    "Retention program"
                ]
            )
        }
        
        return risks_mitigation.get(fase, ([], []))
    
    def analyze_implementation_feasibility(
        self,
        project_scope: str,
        constraints: Dict[str, Any]
    ) -> BusinessInsight:
        """
        Analyze feasibility of implementation plan.
        
        Args:
            project_scope: Description of project scope
            constraints: Budget, timeline, resource constraints
            
        Returns:
            BusinessInsight with feasibility assessment
        """
        
        budget = constraints.get("budget", 1000000)
        timeline = constraints.get("timeline_months", 36)
        resources = constraints.get("resources", 10)
        
        key_findings = []
        recommendations = []
        risk_factors = []
        
        # Budget analysis
        if budget < 500000:
            key_findings.append("Budget constraints require phased approach")
            recommendations.append("Focus on Fase 1 quick wins first")
        elif budget > 2000000:
            key_findings.append("Sufficient budget for comprehensive transformation")
            recommendations.append("Consider accelerated timeline with parallel initiatives")
        
        # Timeline analysis
        if timeline < 24:
            key_findings.append("Aggressive timeline requires focused scope")
            risk_factors.append("Limited time for proper testing and iteration")
        elif timeline > 36:
            key_findings.append("Extended timeline allows for thorough implementation")
            recommendations.append("Include innovation and experimentation phases")
        
        # Resource analysis
        if resources < 5:
            key_findings.append("Limited team requires external support")
            recommendations.append("Partner with implementation consultants")
        elif resources > 15:
            key_findings.append("Strong team enables parallel workstreams")
            recommendations.append("Create specialized sub-teams for each phase")
        
        # Success factors
        key_findings.extend([
            "Phase-based approach reduces risk and enables learning",
            "Quarterly milestones ensure progress tracking",
            "Clear KPIs enable objective success measurement"
        ])
        
        recommendations.extend([
            "Start with 3-month pilot to validate approach",
            "Establish steering committee for governance",
            "Implement weekly progress reviews",
            "Create contingency plans for high-risk items"
        ])
        
        risk_factors.extend([
            "Market changes during implementation",
            "Technology evolution affecting choices",
            "Organizational change resistance"
        ])
        
        return BusinessInsight(
            agent_type=BusinessAnalysisType.STRATEGIC,
            agent_name=self.config.name,
            key_findings=key_findings,
            recommendations=recommendations,
            risk_factors=risk_factors,
            confidence_level="high" if budget > 1000000 and timeline > 24 else "medium",
            supporting_data={
                "budget_adequacy": "Sufficient" if budget > 750000 else "Constrained",
                "timeline_feasibility": "Realistic" if timeline > 24 else "Aggressive",
                "resource_assessment": "Adequate" if resources > 7 else "Limited",
                "success_probability": "75%" if all([budget > 750000, timeline > 24, resources > 7]) else "50%"
            },
            priority_areas=[
                "Foundation establishment",
                "Quick win identification",
                "Team capability building",
                "Risk mitigation planning"
            ]
        )