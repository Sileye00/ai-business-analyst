import pandas as pd
import numpy as np
from typing import Dict, List, Any
from .base_agent import BaseAgent, AgentMessage, AgentResponse
import json

class AnalysisAgent(BaseAgent):
    def __init__(self):
        super().__init__("analysis", "Performs data analysis, trend detection, and forecasting")
    
    async def process(self, message: AgentMessage) -> AgentResponse:
        try:
            if message.message_type == "analyze_data":
                business_data = message.metadata.get("data")
                analysis_type = message.metadata.get("analysis_type", "comprehensive")
                return await self.analyze_business_data(business_data, analysis_type)
            elif message.message_type == "trend_analysis":
                return await self.perform_trend_analysis(message.metadata.get("data"))
            elif message.message_type == "forecast":
                return await self.generate_forecast(message.metadata.get("data"))
            else:
                return AgentResponse(False, None, f"Unknown analysis type: {message.message_type}", self.agent_id)
        except Exception as e:
            return AgentResponse(False, None, f"Analysis error: {str(e)}", self.agent_id)
    
    async def analyze_business_data(self, data: Dict, analysis_type: str) -> AgentResponse:
        if not data:
            return AgentResponse(False, None, "No data provided for analysis", self.agent_id)
        
        analysis_results = {
            "summary": await self.generate_summary(data),
            "trends": await self.identify_trends(data),
            "anomalies": await self.detect_anomalies(data),
            "correlations": await self.find_correlations(data),
            "performance_metrics": await self.calculate_kpis(data)
        }
        
        # Use LLM for intelligent analysis
        llm_prompt = f"""
        Analyze this business data and provide insights:
        {json.dumps(data, indent=2)}
        
        Focus on:
        1. Revenue trends and patterns
        2. Customer behavior insights
        3. Growth opportunities
        4. Risk factors
        5. Performance against industry benchmarks
        """
        
        llm_insights = await self.send_to_llm(
            llm_prompt,
            "You are a senior business analyst. Provide concise, actionable insights."
        )
        
        analysis_results["ai_insights"] = llm_insights
        
        return AgentResponse(True, analysis_results, "Business data analysis completed", self.agent_id)
    
    async def generate_summary(self, data: Dict) -> Dict:
        summary = {
            "total_revenue": data.get("revenue", {}).get("total", 0),
            "total_orders": data.get("orders", {}).get("total", 0),
            "total_customers": data.get("customers", {}).get("total", 0),
            "growth_rate": data.get("metrics", {}).get("growth_rate", 0),
            "data_quality_score": 0.95  # Mock score
        }
        return summary
    
    async def identify_trends(self, data: Dict) -> List[Dict]:
        trends = []
        
        # Revenue trend analysis
        revenue_data = data.get("revenue", {}).get("monthly", [])
        if len(revenue_data) >= 2:
            recent_growth = (revenue_data[-1]["amount"] - revenue_data[-2]["amount"]) / revenue_data[-2]["amount"] * 100
            trends.append({
                "metric": "revenue",
                "trend": "increasing" if recent_growth > 0 else "decreasing",
                "change_percent": round(recent_growth, 2),
                "confidence": 0.85
            })
        
        # Customer growth trend
        customers = data.get("customers", {})
        if customers.get("new_this_month", 0) > 0:
            trends.append({
                "metric": "customer_acquisition",
                "trend": "positive",
                "new_customers": customers.get("new_this_month"),
                "confidence": 0.90
            })
        
        return trends
    
    async def detect_anomalies(self, data: Dict) -> List[Dict]:
        anomalies = []
        
        # Check for unusual patterns
        metrics = data.get("metrics", {})
        churn_rate = metrics.get("churn_rate", 0)
        
        if churn_rate > 0.1:  # 10% threshold
            anomalies.append({
                "type": "high_churn_rate",
                "value": churn_rate,
                "severity": "medium",
                "description": "Customer churn rate is above normal threshold"
            })
        
        return anomalies
    
    async def find_correlations(self, data: Dict) -> List[Dict]:
        correlations = []
        
        # Mock correlation analysis
        correlations.append({
            "variables": ["marketing_spend", "customer_acquisition"],
            "correlation": 0.78,
            "strength": "strong",
            "insight": "Marketing spend strongly correlates with new customer acquisition"
        })
        
        return correlations
    
    async def calculate_kpis(self, data: Dict) -> Dict:
        metrics = data.get("metrics", {})
        customers = data.get("customers", {})
        
        kpis = {
            "customer_lifetime_value": metrics.get("customer_lifetime_value", 0),
            "average_order_value": metrics.get("avg_order_value", 0),
            "customer_retention_rate": customers.get("retention_rate", 0),
            "monthly_recurring_revenue": data.get("revenue", {}).get("total", 0) / 12,
            "customer_acquisition_cost": 45.0  # Mock value
        }
        
        return kpis
    
    async def perform_trend_analysis(self, data: Dict) -> AgentResponse:
        trends = await self.identify_trends(data)
        return AgentResponse(True, trends, "Trend analysis completed", self.agent_id)
    
    async def generate_forecast(self, data: Dict) -> AgentResponse:
        # Simple forecasting logic
        revenue_data = data.get("revenue", {}).get("monthly", [])
        
        if len(revenue_data) < 2:
            return AgentResponse(False, None, "Insufficient data for forecasting", self.agent_id)
        
        # Calculate simple trend
        recent_amounts = [month["amount"] for month in revenue_data[-3:]]
        avg_growth = np.mean(np.diff(recent_amounts)) if len(recent_amounts) > 1 else 0
        
        forecast = {
            "next_month_revenue": revenue_data[-1]["amount"] + avg_growth,
            "confidence_interval": [
                revenue_data[-1]["amount"] + avg_growth * 0.8,
                revenue_data[-1]["amount"] + avg_growth * 1.2
            ],
            "trend_direction": "up" if avg_growth > 0 else "down",
            "forecast_accuracy": 0.75
        }
        
        return AgentResponse(True, forecast, "Revenue forecast generated", self.agent_id)