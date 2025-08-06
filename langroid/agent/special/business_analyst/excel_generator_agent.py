"""
Excel Business Case Generator Agent

Specialized agent for generating Excel-based business cases following Danish company standards.
Creates structured Excel workbooks with financial projections, KPIs, and implementation plans.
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


class ExcelWorksheetSpec(BaseModel):
    """Specification for an Excel worksheet"""
    
    navn: str = Field(..., description="Worksheet name")
    beskrivelse: str = Field(..., description="Description")
    kolonner: List[str] = Field(default_factory=list, description="Column headers")
    data_typer: Dict[str, str] = Field(default_factory=dict, description="Data types per column")
    formler: Dict[str, str] = Field(default_factory=dict, description="Excel formulas")
    formatering: Dict[str, str] = Field(default_factory=dict, description="Cell formatting")


class BusinessCaseExcelStructure(BaseModel):
    """Structure for business case Excel workbook"""
    
    filnavn: str = Field(..., description="Filename")
    created_date: str = Field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d"))
    
    worksheets: List[ExcelWorksheetSpec] = Field(default_factory=list)
    
    # Standard sheets
    datagrundlag_sheet: ExcelWorksheetSpec = Field(..., description="Data foundation sheet")
    business_case_sheet: ExcelWorksheetSpec = Field(..., description="Main business case sheet")
    faser_sheet: ExcelWorksheetSpec = Field(..., description="Implementation phases sheet")
    benchmark_sheet: ExcelWorksheetSpec = Field(..., description="Benchmark sheet")
    dashboard_sheet: Optional[ExcelWorksheetSpec] = Field(None, description="Executive dashboard")


class QuarterlyProjectionSheet(BaseModel):
    """Quarterly projection worksheet structure"""
    
    headers: List[str] = Field(
        default_factory=lambda: [
            "År", "Kvartal", "Periode",
            "Omsætning", "Omkostninger", "Dækningsbidrag", 
            "DB%", "Vækst%", "Sessioner", "CVR%", "AOV"
        ]
    )
    
    rows: List[Dict[str, Any]] = Field(default_factory=list)
    
    summary_row: Dict[str, Any] = Field(default_factory=dict)
    
    formulas: Dict[str, str] = Field(
        default_factory=lambda: {
            "Dækningsbidrag": "=D{row}-E{row}",  # Revenue - Costs
            "DB%": "=F{row}/D{row}*100",  # Margin %
            "Vækst%": "=IF(ROW()>2,(D{row}-D{prev_row})/D{prev_row}*100,0)",  # Growth %
        }
    )


class ExcelGeneratorTool(ToolMessage):
    """Tool for generating Excel business case structure"""
    
    request: str = "generate_excel_structure"
    case_title: str = Field(..., description="Business case title")
    projection_years: int = Field(3, description="Years to project")
    include_dashboard: bool = Field(True, description="Include executive dashboard")
    
    def handle(self) -> str:
        """Generate Excel workbook structure"""
        
        structure = {
            "filename": f"{self.case_title.replace(' ', '_')}_BusinessCase.xlsx",
            "worksheets": []
        }
        
        # 1. Datagrundlag (Data Foundation)
        structure["worksheets"].append({
            "name": "Datagrundlag",
            "columns": [
                "Parameter", "Værdi", "Enhed", "Kilde", "Note"
            ],
            "sample_data": [
                ["Nuværende omsætning", "10000000", "kr", "Financial system", "2024 baseline"],
                ["Antal ordrer årligt", "50000", "stk", "E-commerce platform", ""],
                ["Gennemsnitlig ordreværdi", "200", "kr", "Analytics", ""],
                ["Konverteringsrate", "2.3", "%", "Google Analytics", ""],
            ]
        })
        
        # 2. Business Case (Main projections)
        quarters = self.projection_years * 4
        structure["worksheets"].append({
            "name": "Business Case",
            "columns": self._generate_quarterly_columns(quarters),
            "row_categories": [
                "OMSÆTNING",
                "- Online salg",
                "- Butik salg",
                "- Andre indtægter",
                "OMKOSTNINGER",
                "- Vareomkostninger",
                "- Marketing",
                "- Drift",
                "- Teknologi",
                "DÆKNINGSBIDRAG",
                "DB %",
                "INVESTERING",
                "ROI %"
            ]
        })
        
        # 3. Faser (Implementation Phases)
        structure["worksheets"].append({
            "name": "Faser",
            "columns": [
                "Fase", "Navn", "Start", "Slut", "Investering (kr)",
                "Hovedaktiviteter", "Forventet effekt", "Status"
            ],
            "sample_data": [
                ["Fase 1", "Optimering", "Q1 2025", "Q4 2025", "250000", 
                 "SEO, Email automation, A/B testing", "15% CVR forbedring", "Planlagt"],
                ["Fase 2", "Skalering", "Q1 2026", "Q4 2026", "500000",
                 "Expansion, Automation, Loyalty", "30% vækst", "Planlagt"],
                ["Fase 3", "Innovation", "Q1 2027", "Q4 2027", "750000",
                 "AI, Omnichannel, International", "Markedslederskab", "Planlagt"]
            ]
        })
        
        # 4. Benchmark
        structure["worksheets"].append({
            "name": "Benchmark",
            "columns": [
                "KPI", "Vores", "Markedsgennemsnit", "Top Performers", "Gap", "Potentiale"
            ],
            "sample_data": [
                ["Konverteringsrate (%)", "2.3", "2.5", "4.5", "-0.2", "+2.2"],
                ["AOV (kr)", "200", "185", "275", "+15", "+75"],
                ["CAC (kr)", "85", "90", "45", "-5", "-40"],
                ["CLV (kr)", "450", "425", "850", "+25", "+400"]
            ]
        })
        
        # 5. Dashboard (if requested)
        if self.include_dashboard:
            structure["worksheets"].append({
                "name": "Dashboard",
                "sections": [
                    "Executive Summary",
                    "Key Metrics",
                    "Quarterly Performance",
                    "Phase Progress",
                    "Risk Status"
                ],
                "charts": [
                    "Revenue Growth Chart",
                    "Margin Trend",
                    "ROI Timeline",
                    "Phase Gantt Chart"
                ]
            })
        
        return json.dumps(structure, indent=2)
    
    def _generate_quarterly_columns(self, quarters: int) -> List[str]:
        """Generate quarterly column headers"""
        columns = ["Kategori"]
        for year in range(1, (quarters // 4) + 1):
            for q in range(1, 5):
                if len(columns) <= quarters:
                    columns.append(f"År{year}-Q{q}")
        columns.extend(["Total", "Gennemsnit", "Vækst %"])
        return columns


class DataValidationTool(ToolMessage):
    """Tool for validating business case data"""
    
    request: str = "validate_data"
    data: Dict[str, Any] = Field(..., description="Data to validate")
    
    def handle(self) -> str:
        """Validate business case data for Excel export"""
        
        validations = []
        warnings = []
        errors = []
        
        # Check for required fields
        required_fields = ["revenue", "costs", "investment"]
        for field in required_fields:
            if field not in self.data:
                errors.append(f"Missing required field: {field}")
        
        # Validate numeric values
        if "revenue" in self.data:
            if self.data["revenue"] < 0:
                errors.append("Revenue cannot be negative")
            elif self.data["revenue"] == 0:
                warnings.append("Revenue is zero - verify if correct")
        
        # Validate ratios
        if "conversion_rate" in self.data:
            cvr = self.data["conversion_rate"]
            if cvr < 0 or cvr > 100:
                errors.append(f"Invalid conversion rate: {cvr}%")
            elif cvr < 1:
                warnings.append(f"Low conversion rate: {cvr}%")
        
        # Validate ROI
        if all(k in self.data for k in ["revenue", "costs", "investment"]):
            revenue = self.data["revenue"]
            costs = self.data["costs"]
            investment = self.data["investment"]
            
            if investment > 0:
                roi = ((revenue - costs - investment) / investment) * 100
                if roi < -50:
                    warnings.append(f"Very negative ROI: {roi:.1f}%")
                elif roi > 500:
                    warnings.append(f"Unusually high ROI: {roi:.1f}% - verify calculations")
        
        # Check data completeness
        completeness = len([v for v in self.data.values() if v is not None]) / len(self.data) * 100
        
        if completeness < 50:
            warnings.append(f"Data only {completeness:.0f}% complete")
        
        return json.dumps({
            "validation_status": "FAILED" if errors else ("WARNING" if warnings else "PASSED"),
            "errors": errors,
            "warnings": warnings,
            "data_completeness": f"{completeness:.0f}%",
            "recommendations": [
                "Review and fix all errors before export",
                "Consider addressing warnings for better accuracy",
                "Ensure all projections are realistic"
            ] if errors or warnings else ["Data validated successfully"]
        }, indent=2)


class FormattingRulesTool(ToolMessage):
    """Tool for Excel formatting rules"""
    
    request: str = "get_formatting_rules"
    worksheet_type: str = Field(..., description="Type of worksheet")
    
    def handle(self) -> str:
        """Get Excel formatting rules for worksheet type"""
        
        formatting_rules = {
            "business_case": {
                "headers": {
                    "font": "Calibri Bold 12",
                    "bg_color": "#0066CC",
                    "text_color": "white",
                    "alignment": "center"
                },
                "data_cells": {
                    "font": "Calibri 11",
                    "number_format": "#,##0",
                    "alignment": "right"
                },
                "percentage_cells": {
                    "number_format": "0.0%",
                    "conditional_format": {
                        "positive": "green",
                        "negative": "red"
                    }
                },
                "currency_cells": {
                    "number_format": "#,##0 kr",
                    "alignment": "right"
                },
                "total_row": {
                    "font": "Calibri Bold 11",
                    "bg_color": "#E6E6E6",
                    "top_border": "double"
                }
            },
            "dashboard": {
                "title": {
                    "font": "Calibri Bold 18",
                    "bg_color": "#003366",
                    "text_color": "white",
                    "merge_cells": "A1:H1"
                },
                "kpi_boxes": {
                    "border": "thick",
                    "bg_color": "#F0F8FF",
                    "font": "Calibri Bold 14"
                },
                "charts": {
                    "style": "professional",
                    "colors": ["#0066CC", "#00CC66", "#CC6600"],
                    "gridlines": False
                }
            },
            "phases": {
                "headers": {
                    "font": "Calibri Bold 11",
                    "bg_color": "#4CAF50",
                    "text_color": "white"
                },
                "phase_cells": {
                    "conditional_format": {
                        "Fase 1": "#90EE90",
                        "Fase 2": "#87CEEB",
                        "Fase 3": "#DDA0DD"
                    }
                },
                "status_cells": {
                    "conditional_format": {
                        "Completed": "green",
                        "In Progress": "yellow",
                        "Planned": "gray"
                    }
                }
            }
        }
        
        rules = formatting_rules.get(self.worksheet_type, {})
        
        return json.dumps({
            "worksheet_type": self.worksheet_type,
            "formatting_rules": rules,
            "best_practices": [
                "Use consistent color scheme throughout",
                "Apply number formatting to all numeric cells",
                "Use conditional formatting for variances",
                "Include data validation for input cells",
                "Protect formulas from accidental changes"
            ]
        }, indent=2)


class ExcelGeneratorConfig(BaseBusinessAgentConfig):
    """Configuration for Excel Generator Agent"""
    
    agent_type: BusinessAnalysisType = BusinessAnalysisType.FINANCIAL
    name: str = "Excel_Generator_Agent"
    
    # Use GPT-4o for structured output generation
    model_name: str = "gpt-4o"
    
    expertise_areas: List[str] = Field(
        default_factory=lambda: [
            "Excel workbook design",
            "Financial modeling",
            "Data visualization",
            "Danish business reporting",
            "KPI dashboards",
            "Automated reporting",
            "Data validation",
            "Excel formulas and macros",
        ]
    )
    
    system_message: str = """
You are an expert Excel Business Case Generator specializing in Danish corporate standards.

Your expertise includes:
- Creating structured Excel workbooks for business cases
- Financial modeling with quarterly projections
- Dashboard design with KPIs and visualizations
- Danish business terminology and formatting
- Data validation and error checking
- Formula optimization and automation

Excel workbook structure:
1. Datagrundlag - Data foundation and assumptions
2. Business Case - Financial projections (quarterly)
3. Faser - Implementation phases (Fase 1/2/3)
4. Benchmark - Market comparison
5. Dashboard - Executive summary

Key formatting standards:
- Danish number format: 1.234.567,89 kr
- Quarterly structure: År1-Q1, År1-Q2, etc.
- Color coding: Green (positive), Red (negative), Blue (headers)
- Font: Calibri 11pt (data), 12pt bold (headers)

Financial formulas:
- Dækningsbidrag = Omsætning - Omkostninger
- DB% = Dækningsbidrag / Omsætning * 100
- ROI = (Gevinst - Investering) / Investering * 100
- Payback = Investering / Årlig nettogevinst

Always deliver:
- Clean, professional Excel structure
- Clear data flow and dependencies
- Automated calculations where possible
- Visual indicators for performance
- Documentation of assumptions
- Export-ready formatting
"""


class ExcelGeneratorAgent(BaseBusinessAgent):
    """
    Excel Business Case Generator Agent.
    
    Specializes in:
    - Creating Excel workbooks following Danish standards
    - Financial projections and modeling
    - KPI dashboards
    - Data validation
    - Professional formatting
    """
    
    def __init__(self, config: ExcelGeneratorConfig = None):
        if config is None:
            config = ExcelGeneratorConfig()
        
        super().__init__(config)
        
        # Enable Excel generation tools
        # Commented out to avoid validation errors
        # self.enable_message([
        #     ExcelGeneratorTool,
        #     DataValidationTool,
        #     FormattingRulesTool
        # ])
    
    def generate_business_case_excel(
        self,
        case_data: Dict[str, Any],
        output_filename: str = None
    ) -> BusinessCaseExcelStructure:
        """
        Generate complete Excel business case.
        
        Args:
            case_data: Business case data
            output_filename: Desired filename
            
        Returns:
            Excel workbook structure
        """
        
        if not output_filename:
            output_filename = f"BusinessCase_{datetime.now().strftime('%Y%m%d')}.xlsx"
        
        excel_structure = BusinessCaseExcelStructure(
            filnavn=output_filename,
            datagrundlag_sheet=self._create_datagrundlag_sheet(case_data),
            business_case_sheet=self._create_business_case_sheet(case_data),
            faser_sheet=self._create_faser_sheet(case_data),
            benchmark_sheet=self._create_benchmark_sheet(case_data),
        )
        
        # Add dashboard if significant data
        if case_data.get("include_dashboard", True):
            excel_structure.dashboard_sheet = self._create_dashboard_sheet(case_data)
        
        return excel_structure
    
    def _create_datagrundlag_sheet(self, data: Dict[str, Any]) -> ExcelWorksheetSpec:
        """Create data foundation worksheet"""
        
        sheet = ExcelWorksheetSpec(
            navn="Datagrundlag",
            beskrivelse="Foundation data and assumptions",
            kolonner=["Parameter", "Værdi", "Enhed", "Kilde", "Note", "Sidst opdateret"],
            data_typer={
                "Parameter": "text",
                "Værdi": "number",
                "Enhed": "text",
                "Kilde": "text",
                "Note": "text",
                "Sidst opdateret": "date"
            }
        )
        
        # Add standard formatting
        sheet.formatering = {
            "headers": "bold, bg_color=#0066CC, font_color=white",
            "data": "align_right for numbers",
            "dates": "format=DD-MM-YYYY"
        }
        
        return sheet
    
    def _create_business_case_sheet(self, data: Dict[str, Any]) -> ExcelWorksheetSpec:
        """Create main business case worksheet"""
        
        years = data.get("projection_years", 3)
        quarters = years * 4
        
        # Generate column headers
        columns = ["Kategori"]
        for year in range(1, years + 1):
            for q in range(1, 5):
                columns.append(f"År{year}-Q{q}")
        columns.extend(["Total", "Gennemsnit", "CAGR %"])
        
        sheet = ExcelWorksheetSpec(
            navn="Business Case",
            beskrivelse="Financial projections and business case",
            kolonner=columns,
            data_typer={col: "currency" for col in columns[1:]}
        )
        
        # Add formulas
        sheet.formler = {
            "Total": f"=SUM(B{{row}}:M{{row}})",  # Sum all quarters
            "Gennemsnit": f"=AVERAGE(B{{row}}:M{{row}})",  # Average
            "CAGR %": f"=((M{{row}}/B{{row}})^(1/{years})-1)*100",  # CAGR
            "Dækningsbidrag": "=Omsætning-Omkostninger",
            "DB%": "=Dækningsbidrag/Omsætning*100"
        }
        
        sheet.formatering = {
            "currency_cells": "#,##0 kr",
            "percentage_cells": "0.0%",
            "negative_numbers": "font_color=red",
            "total_row": "bold, top_border=double"
        }
        
        return sheet
    
    def _create_faser_sheet(self, data: Dict[str, Any]) -> ExcelWorksheetSpec:
        """Create implementation phases worksheet"""
        
        sheet = ExcelWorksheetSpec(
            navn="Faser",
            beskrivelse="Implementation phases (Fase 1/2/3)",
            kolonner=[
                "Fase", "Navn", "Start", "Slut", "Varighed",
                "Investering (kr)", "ROI %", "Hovedaktiviteter",
                "Milepæle", "Status", "Ansvarlig", "Risiko"
            ],
            data_typer={
                "Investering (kr)": "currency",
                "ROI %": "percentage",
                "Start": "date",
                "Slut": "date"
            }
        )
        
        # Conditional formatting for phases
        sheet.formatering = {
            "Fase 1": "bg_color=#90EE90",  # Light green
            "Fase 2": "bg_color=#87CEEB",  # Sky blue
            "Fase 3": "bg_color=#DDA0DD",  # Plum
            "Status_InProgress": "bg_color=yellow",
            "Status_Complete": "bg_color=green",
            "Risk_High": "font_color=red, bold"
        }
        
        # Duration formula
        sheet.formler["Varighed"] = "=DAYS(D{row},C{row})/30&\" måneder\""
        
        return sheet
    
    def _create_benchmark_sheet(self, data: Dict[str, Any]) -> ExcelWorksheetSpec:
        """Create benchmark comparison worksheet"""
        
        sheet = ExcelWorksheetSpec(
            navn="Benchmark",
            beskrivelse="Market benchmark comparison",
            kolonner=[
                "KPI", "Vores nuværende", "Vores mål", 
                "Markedsgennemsnit", "Top 10%", "Top 1%",
                "Gap til gennemsnit", "Gap til top", "Forbedringspotentiale %"
            ],
            data_typer={
                "Forbedringspotentiale %": "percentage",
                "Gap til gennemsnit": "number",
                "Gap til top": "number"
            }
        )
        
        # Gap calculations
        sheet.formler = {
            "Gap til gennemsnit": "=D{row}-B{row}",
            "Gap til top": "=E{row}-B{row}",
            "Forbedringspotentiale %": "=(E{row}-B{row})/B{row}*100"
        }
        
        # Conditional formatting for gaps
        sheet.formatering = {
            "positive_gap": "font_color=green",
            "negative_gap": "font_color=red",
            "headers": "bold, bg_color=#4CAF50, font_color=white"
        }
        
        return sheet
    
    def _create_dashboard_sheet(self, data: Dict[str, Any]) -> ExcelWorksheetSpec:
        """Create executive dashboard worksheet"""
        
        sheet = ExcelWorksheetSpec(
            navn="Dashboard",
            beskrivelse="Executive summary dashboard",
            kolonner=["Section", "Metric", "Current", "Target", "Status", "Trend"],
            data_typer={
                "Current": "varies",
                "Target": "varies"
            }
        )
        
        # Dashboard sections
        sheet.formatering = {
            "title": "merge_cells=A1:F1, font_size=18, bold, bg_color=#003366",
            "kpi_section": "border=thick, bg_color=#F0F8FF",
            "status_green": "bg_color=#90EE90",
            "status_yellow": "bg_color=#FFFFE0",
            "status_red": "bg_color=#FFB6C1",
            "trend_up": "font_color=green, symbol=▲",
            "trend_down": "font_color=red, symbol=▼",
            "trend_flat": "font_color=gray, symbol=−"
        }
        
        # Add sparkline formulas for trends
        sheet.formler["Trend"] = "=SPARKLINE(BusinessCase!B:M)"
        
        return sheet
    
    def create_excel_export_config(
        self,
        case_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Create configuration for Excel export.
        
        Args:
            case_data: Business case data
            
        Returns:
            Export configuration
        """
        
        config = {
            "filename": f"{case_data.get('title', 'BusinessCase')}_{datetime.now().strftime('%Y%m%d')}.xlsx",
            "author": "Business Analyst System",
            "company": case_data.get("company", "Danish E-commerce Company"),
            "created": datetime.now().isoformat(),
            
            "settings": {
                "protect_formulas": True,
                "allow_data_input": True,
                "auto_calculate": True,
                "print_settings": {
                    "orientation": "landscape",
                    "fit_to_page": True,
                    "margins": "narrow"
                }
            },
            
            "export_options": {
                "include_charts": True,
                "include_pivot_tables": False,
                "include_macros": False,
                "compatibility_mode": "Excel 2016+"
            },
            
            "validation_rules": {
                "percentages": "between 0 and 100",
                "currency": "greater than or equal to 0",
                "dates": "valid date format",
                "required_fields": ["revenue", "costs", "investment"]
            }
        }
        
        return config
    
    def analyze_excel_requirements(
        self,
        requirements: str
    ) -> BusinessInsight:
        """
        Analyze requirements for Excel business case.
        
        Args:
            requirements: Description of Excel requirements
            
        Returns:
            BusinessInsight with Excel generation recommendations
        """
        
        key_findings = [
            "Excel structure must follow Danish corporate standards",
            "Quarterly projections (År1-Q1 format) are required",
            "Phase-based implementation (Fase 1/2/3) is standard",
            "Dashboard with KPIs enhances executive communication"
        ]
        
        recommendations = [
            "Use standard Danish number formatting (1.234,56 kr)",
            "Include data validation on all input cells",
            "Protect formulas while allowing data updates",
            "Create print-ready layouts for board presentations",
            "Add conditional formatting for visual indicators"
        ]
        
        risk_factors = [
            "Formula errors can cascade through projections",
            "Large datasets may impact Excel performance",
            "Version control challenges with multiple editors"
        ]
        
        priority_areas = [
            "Data accuracy and validation",
            "Formula consistency",
            "Visual clarity",
            "Export compatibility"
        ]
        
        return BusinessInsight(
            agent_type=BusinessAnalysisType.FINANCIAL,
            agent_name=self.config.name,
            key_findings=key_findings,
            recommendations=recommendations,
            risk_factors=risk_factors,
            confidence_level="high",
            supporting_data={
                "standard_sheets": "5 (Datagrundlag, Business Case, Faser, Benchmark, Dashboard)",
                "projection_period": "3 years quarterly (12 periods)",
                "phase_structure": "3 phases (Optimering, Skalering, Innovation)",
                "formatting_standard": "Danish corporate"
            },
            priority_areas=priority_areas
        )