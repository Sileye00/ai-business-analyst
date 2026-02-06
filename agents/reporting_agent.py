from typing import Dict, List, Any
from .base_agent import BaseAgent, AgentMessage, AgentResponse
import json
from datetime import datetime, timedelta

class ReportingAgent(BaseAgent):
    def __init__(self):
        super().__init__("reporting", "Generates executive reports, dashboards, and presentations")
        self.report_types = [
            "executive_summary",
            "financial_report",
            "customer_analytics",
            "performance_dashboard",
            "trend_report"
        ]
    
    async def process(self, message: AgentMessage) -> AgentResponse:
        try:
            if message.message_type == "generate_report":
                report_type = message.metadata.get("report_type", "executive_summary")
                data = message.metadata.get("data")
                insights = message.metadata.get("insights")
                return await self.generate_report(report_type, data, insights)
            elif message.message_type == "create_dashboard":
                return await self.create_dashboard_config(message.metadata.get("data"))
            elif message.message_type == "export_data":
                return await self.export_data(message.metadata.get("data"), message.metadata.get("format", "json"))
            else:
                return AgentResponse(False, None, f"Unknown report type: {message.message_type}", self.agent_id)
        except Exception as e:
            return AgentResponse(False, None, f"Reporting error: {str(e)}", self.agent_id)
    
    async def generate_report(self, report_type: str, data: Dict, insights: Dict) -> AgentResponse:
        if report_type == "executive_summary":
            report = await self.create_executive_summary(data, insights)
        elif report_type == "financial_report":
            report = await self.create_financial_report(data)
        elif report_type == "customer_analytics":
            report = await self.create_customer_analytics_report(data)
        elif report_type == "performance_dashboard":
            report = await self.create_performance_dashboard(data, insights)
        elif report_type == "trend_report":
            report = await self.create_trend_report(data, insights)
        else:
            return AgentResponse(False, None, f"Unsupported report type: {report_type}", self.agent_id)
        
        return AgentResponse(True, report, f"{report_type} generated successfully", self.agent_id)
    
    async def create_executive_summary(self, data: Dict, insights: Dict) -> Dict:
        # Generate executive summary using LLM
        summary_prompt = f"""
        Create an executive summary report based on this business data and insights:
        
        Business Data: {json.dumps(data, indent=2)}
        AI Insights: {json.dumps(insights, indent=2)}
        
        Include:
        1. Key Performance Highlights
        2. Critical Business Metrics
        3. Top 3 Opportunities
        4. Top 3 Risks
        5. Recommended Actions
        6. Financial Outlook
        
        Keep it concise and executive-focused (2-3 paragraphs per section).
        """
        
        llm_summary = await self.send_to_llm(
            summary_prompt,
            "You are creating an executive summary for C-level executives. Be concise, data-driven, and action-oriented."
        )
        
        # Structure the report
        report = {
            "report_type": "Executive Summary",
            "generated_at": datetime.now().isoformat(),
            "period": "Last 30 Days",
            "executive_summary": llm_summary,
            "key_metrics": {
                "total_revenue": data.get("revenue", {}).get("total", 0),
                "revenue_growth": insights.get("structured_insights", [{}])[0].get("expected_revenue_increase", "N/A"),
                "customer_count": data.get("customers", {}).get("total", 0),
                "customer_retention": data.get("customers", {}).get("retention_rate", 0),
                "avg_order_value": data.get("metrics", {}).get("avg_order_value", 0)
            },
            "top_opportunities": [
                insight.get("title", "N/A") for insight in insights.get("structured_insights", [])[:3]
            ],
            "priority_actions": insights.get("priority_actions", [])[:3],
            "quick_wins": insights.get("quick_wins", [])[:3]
        }
        
        return report
    
    async def create_financial_report(self, data: Dict) -> Dict:
        revenue_data = data.get("revenue", {})
        metrics = data.get("metrics", {})
        
        report = {
            "report_type": "Financial Performance Report",
            "generated_at": datetime.now().isoformat(),
            "period": "Last 4 Months",
            "revenue_analysis": {
                "total_revenue": revenue_data.get("total", 0),
                "monthly_breakdown": revenue_data.get("monthly", []),
                "growth_rate": metrics.get("growth_rate", 0),
                "revenue_per_customer": revenue_data.get("total", 0) / max(data.get("customers", {}).get("total", 1), 1)
            },
            "profitability_metrics": {
                "gross_margin": 0.65,  # Mock data
                "operating_margin": 0.25,
                "net_margin": 0.18,
                "customer_acquisition_cost": 45.0,
                "customer_lifetime_value": metrics.get("customer_lifetime_value", 0)
            },
            "cash_flow": {
                "operating_cash_flow": revenue_data.get("total", 0) * 0.3,
                "free_cash_flow": revenue_data.get("total", 0) * 0.22,
                "burn_rate": 15000  # Monthly
            },
            "financial_ratios": {
                "ltv_cac_ratio": metrics.get("customer_lifetime_value", 0) / 45.0 if metrics.get("customer_lifetime_value", 0) > 0 else 0,
                "monthly_churn_rate": metrics.get("churn_rate", 0),
                "revenue_growth_rate": metrics.get("growth_rate", 0)
            }
        }
        
        return report
    
    async def create_customer_analytics_report(self, data: Dict) -> Dict:
        customers = data.get("customers", {})
        orders = data.get("orders", {})
        
        report = {
            "report_type": "Customer Analytics Report",
            "generated_at": datetime.now().isoformat(),
            "customer_overview": {
                "total_customers": customers.get("total", 0),
                "new_customers": customers.get("new_this_month", 0),
                "retention_rate": customers.get("retention_rate", 0),
                "customer_segments": customers.get("segments", {})
            },
            "customer_behavior": {
                "avg_order_frequency": 2.3,  # Mock data
                "avg_session_duration": "4m 32s",
                "bounce_rate": 0.42,
                "conversion_rate": 0.034,
                "top_products": orders.get("top_products", [])
            },
            "customer_journey": {
                "acquisition_channels": {
                    "organic_search": 0.35,
                    "paid_ads": 0.28,
                    "social_media": 0.18,
                    "referrals": 0.12,
                    "direct": 0.07
                },
                "conversion_funnel": {
                    "visitors": 10000,
                    "leads": 850,
                    "customers": 67,
                    "conversion_rate": 0.67
                }
            },
            "customer_satisfaction": {
                "nps_score": 42,
                "satisfaction_rating": 4.2,
                "support_tickets": 23,
                "resolution_time": "2.4 hours"
            }
        }
        
        return report
    
    async def create_performance_dashboard(self, data: Dict, insights: Dict) -> Dict:
        dashboard = {
            "dashboard_type": "Performance Dashboard",
            "generated_at": datetime.now().isoformat(),
            "widgets": [
                {
                    "type": "metric_card",
                    "title": "Total Revenue",
                    "value": data.get("revenue", {}).get("total", 0),
                    "format": "currency",
                    "trend": "up",
                    "change": "+12.5%"
                },
                {
                    "type": "metric_card",
                    "title": "Active Customers",
                    "value": data.get("customers", {}).get("total", 0),
                    "format": "number",
                    "trend": "up",
                    "change": "+8.3%"
                },
                {
                    "type": "chart",
                    "title": "Revenue Trend",
                    "chart_type": "line",
                    "data": data.get("revenue", {}).get("monthly", [])
                },
                {
                    "type": "chart",
                    "title": "Top Products",
                    "chart_type": "bar",
                    "data": data.get("orders", {}).get("top_products", [])
                },
                {
                    "type": "alert_panel",
                    "title": "Priority Actions",
                    "alerts": insights.get("priority_actions", [])[:5]
                },
                {
                    "type": "insight_panel",
                    "title": "Quick Wins",
                    "insights": insights.get("quick_wins", [])[:3]
                }
            ],
            "filters": {
                "date_range": "last_30_days",
                "customer_segment": "all",
                "product_category": "all"
            }
        }
        
        return dashboard
    
    async def create_trend_report(self, data: Dict, insights: Dict) -> Dict:
        trends = insights.get("structured_insights", [])
        
        report = {
            "report_type": "Business Trends Report",
            "generated_at": datetime.now().isoformat(),
            "trend_analysis": {
                "revenue_trends": [
                    trend for trend in trends if trend.get("category") == "revenue_optimization"
                ],
                "customer_trends": [
                    trend for trend in trends if trend.get("category") == "customer_retention"
                ],
                "operational_trends": [
                    trend for trend in trends if trend.get("category") == "operational_efficiency"
                ]
            },
            "market_indicators": {
                "industry_growth_rate": 0.08,  # Mock data
                "market_share": 0.03,
                "competitive_position": "Growing",
                "market_sentiment": "Positive"
            },
            "predictive_insights": {
                "next_quarter_forecast": {
                    "revenue": data.get("revenue", {}).get("total", 0) * 1.15,
                    "customers": data.get("customers", {}).get("total", 0) * 1.08,
                    "confidence": 0.78
                },
                "growth_opportunities": insights.get("strategic_initiatives", [])[:3],
                "risk_factors": [
                    "Market saturation in current segments",
                    "Increased competition from new entrants",
                    "Economic uncertainty affecting customer spending"
                ]
            }
        }
        
        return report
    
    async def create_dashboard_config(self, data: Dict) -> AgentResponse:
        config = {
            "dashboard_id": f"dashboard_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "layout": "grid",
            "refresh_interval": 300,  # 5 minutes
            "widgets": [
                {
                    "id": "revenue_metric",
                    "type": "metric",
                    "position": {"x": 0, "y": 0, "w": 3, "h": 2},
                    "data_source": "revenue.total",
                    "title": "Total Revenue"
                },
                {
                    "id": "customer_metric",
                    "type": "metric",
                    "position": {"x": 3, "y": 0, "w": 3, "h": 2},
                    "data_source": "customers.total",
                    "title": "Total Customers"
                },
                {
                    "id": "revenue_chart",
                    "type": "line_chart",
                    "position": {"x": 0, "y": 2, "w": 6, "h": 4},
                    "data_source": "revenue.monthly",
                    "title": "Revenue Trend"
                }
            ],
            "filters": ["date_range", "customer_segment"],
            "export_options": ["pdf", "excel", "png"]
        }
        
        return AgentResponse(True, config, "Dashboard configuration created", self.agent_id)
    
    async def export_data(self, data: Dict, format: str) -> AgentResponse:
        if format == "json":
            exported_data = json.dumps(data, indent=2)
        elif format == "csv":
            # Mock CSV export
            exported_data = "metric,value\nrevenue,125000.50\ncustomers,890\norders,1250"
        elif format == "excel":
            exported_data = {"message": "Excel export would be generated here", "format": "xlsx"}
        else:
            return AgentResponse(False, None, f"Unsupported export format: {format}", self.agent_id)
        
        export_result = {
            "format": format,
            "data": exported_data,
            "generated_at": datetime.now().isoformat(),
            "file_size": len(str(exported_data)) if isinstance(exported_data, str) else 0
        }
        
        return AgentResponse(True, export_result, f"Data exported in {format} format", self.agent_id)