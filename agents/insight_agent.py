from typing import Dict, List, Any
from .base_agent import BaseAgent, AgentMessage, AgentResponse
import json

class InsightAgent(BaseAgent):
    def __init__(self):
        super().__init__("insight", "Generates actionable business insights and recommendations")
        self.insight_categories = [
            "revenue_optimization",
            "customer_retention",
            "cost_reduction",
            "market_expansion",
            "operational_efficiency"
        ]
    
    async def process(self, message: AgentMessage) -> AgentResponse:
        try:
            if message.message_type == "generate_insights":
                analysis_data = message.metadata.get("analysis_data")
                business_context = message.metadata.get("business_context", {})
                return await self.generate_business_insights(analysis_data, business_context)
            elif message.message_type == "prioritize_recommendations":
                recommendations = message.metadata.get("recommendations", [])
                return await self.prioritize_recommendations(recommendations)
            elif message.message_type == "risk_assessment":
                data = message.metadata.get("data")
                return await self.assess_business_risks(data)
            else:
                return AgentResponse(False, None, f"Unknown insight type: {message.message_type}", self.agent_id)
        except Exception as e:
            return AgentResponse(False, None, f"Insight generation error: {str(e)}", self.agent_id)
    
    async def generate_business_insights(self, analysis_data: Dict, business_context: Dict) -> AgentResponse:
        if not analysis_data:
            return AgentResponse(False, None, "No analysis data provided", self.agent_id)
        
        # Extract key metrics for insight generation
        trends = analysis_data.get("trends", [])
        kpis = analysis_data.get("performance_metrics", {})
        anomalies = analysis_data.get("anomalies", [])
        
        # Generate insights using LLM
        insight_prompt = f"""
        Based on this business analysis data, generate specific, actionable insights:
        
        Trends: {json.dumps(trends, indent=2)}
        KPIs: {json.dumps(kpis, indent=2)}
        Anomalies: {json.dumps(anomalies, indent=2)}
        
        Provide insights in these categories:
        1. Revenue Growth Opportunities
        2. Customer Experience Improvements
        3. Operational Efficiency Gains
        4. Risk Mitigation Strategies
        5. Market Positioning Recommendations
        
        Format each insight with:
        - Clear recommendation
        - Expected impact
        - Implementation difficulty (1-5)
        - Timeline estimate
        """
        
        llm_insights = await self.send_to_llm(
            insight_prompt,
            "You are a strategic business consultant. Provide specific, actionable recommendations with clear business impact."
        )
        
        # Generate structured insights
        structured_insights = await self.create_structured_insights(analysis_data)
        
        insights_result = {
            "ai_generated_insights": llm_insights,
            "structured_insights": structured_insights,
            "priority_actions": await self.identify_priority_actions(analysis_data),
            "quick_wins": await self.identify_quick_wins(analysis_data),
            "strategic_initiatives": await self.identify_strategic_initiatives(analysis_data)
        }
        
        return AgentResponse(True, insights_result, "Business insights generated successfully", self.agent_id)
    
    async def create_structured_insights(self, analysis_data: Dict) -> List[Dict]:
        insights = []
        
        # Revenue optimization insights
        kpis = analysis_data.get("performance_metrics", {})
        aov = kpis.get("average_order_value", 0)
        
        if aov > 0 and aov < 150:  # Threshold for improvement
            insights.append({
                "category": "revenue_optimization",
                "title": "Increase Average Order Value",
                "description": f"Current AOV is ${aov:.2f}. Implement upselling strategies to increase to $150+",
                "impact": "high",
                "effort": 3,
                "timeline": "2-3 months",
                "expected_revenue_increase": "15-25%"
            })
        
        # Customer retention insights
        retention_rate = analysis_data.get("summary", {}).get("total_customers", 0)
        if retention_rate > 0:
            insights.append({
                "category": "customer_retention",
                "title": "Implement Customer Loyalty Program",
                "description": "Create a points-based loyalty program to increase repeat purchases",
                "impact": "medium",
                "effort": 4,
                "timeline": "3-4 months",
                "expected_retention_increase": "10-15%"
            })
        
        # Operational efficiency
        trends = analysis_data.get("trends", [])
        for trend in trends:
            if trend.get("metric") == "customer_acquisition" and trend.get("trend") == "positive":
                insights.append({
                    "category": "operational_efficiency",
                    "title": "Automate Customer Onboarding",
                    "description": "Streamline new customer onboarding to handle increased acquisition",
                    "impact": "medium",
                    "effort": 2,
                    "timeline": "1-2 months",
                    "expected_cost_savings": "20-30%"
                })
        
        return insights
    
    async def identify_priority_actions(self, analysis_data: Dict) -> List[Dict]:
        priority_actions = []
        
        # Check for critical issues
        anomalies = analysis_data.get("anomalies", [])
        for anomaly in anomalies:
            if anomaly.get("severity") == "high":
                priority_actions.append({
                    "action": f"Address {anomaly.get('type')}",
                    "urgency": "immediate",
                    "description": anomaly.get("description"),
                    "estimated_impact": "Prevent revenue loss"
                })
        
        # Growth opportunities
        trends = analysis_data.get("trends", [])
        for trend in trends:
            if trend.get("trend") == "increasing" and trend.get("confidence", 0) > 0.8:
                priority_actions.append({
                    "action": f"Capitalize on {trend.get('metric')} growth",
                    "urgency": "high",
                    "description": f"Invest more in {trend.get('metric')} as it shows {trend.get('change_percent')}% growth",
                    "estimated_impact": "Accelerate growth trajectory"
                })
        
        return priority_actions
    
    async def identify_quick_wins(self, analysis_data: Dict) -> List[Dict]:
        quick_wins = [
            {
                "title": "Optimize Email Marketing",
                "description": "Segment email campaigns based on customer behavior data",
                "effort": 1,
                "timeline": "1-2 weeks",
                "expected_impact": "5-10% increase in email conversion"
            },
            {
                "title": "Update Product Descriptions",
                "description": "Enhance top-selling product descriptions with customer benefits",
                "effort": 2,
                "timeline": "2-3 weeks",
                "expected_impact": "3-7% increase in conversion rate"
            },
            {
                "title": "Implement Exit-Intent Popups",
                "description": "Capture abandoning visitors with targeted offers",
                "effort": 1,
                "timeline": "1 week",
                "expected_impact": "2-5% reduction in bounce rate"
            }
        ]
        
        return quick_wins
    
    async def identify_strategic_initiatives(self, analysis_data: Dict) -> List[Dict]:
        strategic_initiatives = [
            {
                "title": "Customer Data Platform Implementation",
                "description": "Centralize customer data for better personalization and insights",
                "effort": 5,
                "timeline": "6-9 months",
                "investment_required": "$50,000-$100,000",
                "expected_roi": "200-300% over 2 years"
            },
            {
                "title": "AI-Powered Recommendation Engine",
                "description": "Implement machine learning for personalized product recommendations",
                "effort": 4,
                "timeline": "4-6 months",
                "investment_required": "$30,000-$60,000",
                "expected_roi": "150-250% over 18 months"
            }
        ]
        
        return strategic_initiatives
    
    async def prioritize_recommendations(self, recommendations: List[Dict]) -> AgentResponse:
        # Score recommendations based on impact, effort, and timeline
        scored_recommendations = []
        
        for rec in recommendations:
            impact_score = {"high": 3, "medium": 2, "low": 1}.get(rec.get("impact", "low"), 1)
            effort_score = 6 - rec.get("effort", 3)  # Lower effort = higher score
            timeline_score = {"1-2 weeks": 5, "1 month": 4, "2-3 months": 3, "3-6 months": 2, "6+ months": 1}.get(rec.get("timeline", "3-6 months"), 2)
            
            total_score = (impact_score * 0.5) + (effort_score * 0.3) + (timeline_score * 0.2)
            
            scored_recommendations.append({
                **rec,
                "priority_score": round(total_score, 2),
                "priority_rank": 0  # Will be set after sorting
            })
        
        # Sort by priority score
        scored_recommendations.sort(key=lambda x: x["priority_score"], reverse=True)
        
        # Assign ranks
        for i, rec in enumerate(scored_recommendations):
            rec["priority_rank"] = i + 1
        
        return AgentResponse(True, scored_recommendations, "Recommendations prioritized successfully", self.agent_id)
    
    async def assess_business_risks(self, data: Dict) -> AgentResponse:
        risks = []
        
        # Financial risks
        metrics = data.get("metrics", {})
        churn_rate = metrics.get("churn_rate", 0)
        
        if churn_rate > 0.08:
            risks.append({
                "type": "customer_churn",
                "severity": "high" if churn_rate > 0.15 else "medium",
                "probability": 0.8,
                "impact": "Revenue decline and increased acquisition costs",
                "mitigation": "Implement retention campaigns and improve customer experience"
            })
        
        # Market risks
        growth_rate = metrics.get("growth_rate", 0)
        if growth_rate < 5:
            risks.append({
                "type": "slow_growth",
                "severity": "medium",
                "probability": 0.7,
                "impact": "Falling behind competitors and missing market opportunities",
                "mitigation": "Invest in marketing and product development"
            })
        
        risk_assessment = {
            "identified_risks": risks,
            "overall_risk_score": sum(r.get("probability", 0) for r in risks) / len(risks) if risks else 0,
            "risk_mitigation_plan": await self.create_risk_mitigation_plan(risks)
        }
        
        return AgentResponse(True, risk_assessment, "Business risk assessment completed", self.agent_id)
    
    async def create_risk_mitigation_plan(self, risks: List[Dict]) -> List[Dict]:
        mitigation_plan = []
        
        for risk in risks:
            mitigation_plan.append({
                "risk_type": risk.get("type"),
                "action_items": [
                    f"Monitor {risk.get('type')} metrics weekly",
                    f"Implement {risk.get('mitigation')}",
                    "Set up automated alerts for threshold breaches"
                ],
                "timeline": "Immediate to 3 months",
                "responsible_team": "Operations & Marketing"
            })
        
        return mitigation_plan