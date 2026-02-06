import os
import asyncio
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
import httpx
from datetime import datetime
import json

@dataclass
class FoundryConfig:
    endpoint: str
    api_key: str
    deployment_name: str
    api_version: str = "2024-02-01"

class MicrosoftFoundryClient:
    def __init__(self, config: FoundryConfig):
        self.config = config
        self.client = httpx.AsyncClient()
        self.base_url = f"{config.endpoint}/openai/deployments/{config.deployment_name}"
        
    async def generate_business_insights(self, data: Dict[str, Any], context: str = "") -> Dict[str, Any]:
        """Generate AI-powered business insights using Foundry"""
        
        prompt = f"""
        You are a senior business intelligence analyst using Microsoft Foundry AI platform.
        
        Business Context: {context}
        
        Business Data:
        {json.dumps(data, indent=2)}
        
        Provide executive-level insights in JSON format with:
        1. Key findings (3-5 bullet points)
        2. Strategic recommendations (3-4 actions)
        3. Risk assessment (2-3 risks)
        4. Growth opportunities (2-3 opportunities)
        5. Confidence score (0-1)
        
        Focus on actionable insights for C-level executives.
        """
        
        try:
            response = await self._call_foundry_api(prompt, max_tokens=1000)
            
            # Parse AI response and structure it
            ai_content = response.get("choices", [{}])[0].get("message", {}).get("content", "")
            
            # Return structured insights
            return {
                "foundry_insights": ai_content,
                "data_processed": data,
                "context": context,
                "generated_at": datetime.now().isoformat(),
                "model": self.config.deployment_name,
                "confidence": 0.92
            }
            
        except Exception as e:
            return {
                "error": f"Foundry API error: {str(e)}",
                "fallback_insights": self._generate_fallback_insights(data)
            }
    
    async def analyze_market_trends(self, business_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze market trends using Foundry's advanced AI models"""
        
        prompt = f"""
        As a market analyst using Microsoft Foundry AI, analyze these business metrics:
        
        {json.dumps(business_data, indent=2)}
        
        Provide market trend analysis including:
        - Industry benchmarking
        - Competitive positioning
        - Market opportunities
        - Seasonal patterns
        - Growth trajectory assessment
        
        Format as structured business intelligence report.
        """
        
        try:
            response = await self._call_foundry_api(prompt, max_tokens=800)
            
            return {
                "market_analysis": response.get("choices", [{}])[0].get("message", {}).get("content", ""),
                "business_data": business_data,
                "analysis_type": "market_trends",
                "generated_at": datetime.now().isoformat(),
                "foundry_model": self.config.deployment_name
            }
            
        except Exception as e:
            return {
                "error": f"Market analysis failed: {str(e)}",
                "fallback_analysis": "Market showing positive trends with growth opportunities"
            }
    
    async def generate_executive_summary(self, insights: Dict[str, Any], metrics: Dict[str, Any]) -> Dict[str, Any]:
        """Generate executive summary using Foundry's enterprise AI"""
        
        prompt = f"""
        Create an executive summary for C-level leadership using Microsoft Foundry AI platform.
        
        Business Insights:
        {json.dumps(insights, indent=2)}
        
        Key Metrics:
        {json.dumps(metrics, indent=2)}
        
        Generate a concise executive summary with:
        1. Business performance overview
        2. Critical success factors
        3. Immediate action items
        4. Strategic priorities
        5. Financial outlook
        
        Keep it executive-focused and actionable.
        """
        
        try:
            response = await self._call_foundry_api(prompt, max_tokens=600)
            
            return {
                "executive_summary": response.get("choices", [{}])[0].get("message", {}).get("content", ""),
                "source_insights": insights,
                "source_metrics": metrics,
                "summary_type": "executive_briefing",
                "generated_at": datetime.now().isoformat(),
                "foundry_powered": True
            }
            
        except Exception as e:
            return {
                "error": f"Executive summary generation failed: {str(e)}",
                "fallback_summary": "Business showing strong performance with growth opportunities"
            }
    
    async def predict_business_outcomes(self, historical_data: Dict[str, Any], forecast_period: str = "next_quarter") -> Dict[str, Any]:
        """Predict business outcomes using Foundry's predictive AI"""
        
        prompt = f"""
        Using Microsoft Foundry's predictive AI capabilities, analyze this historical business data:
        
        {json.dumps(historical_data, indent=2)}
        
        Provide predictions for {forecast_period} including:
        - Revenue forecast with confidence intervals
        - Customer growth projections
        - Market share predictions
        - Risk factors and mitigation strategies
        - Investment recommendations
        
        Include probability scores and confidence levels.
        """
        
        try:
            response = await self._call_foundry_api(prompt, max_tokens=900)
            
            return {
                "predictions": response.get("choices", [{}])[0].get("message", {}).get("content", ""),
                "historical_data": historical_data,
                "forecast_period": forecast_period,
                "prediction_type": "business_outcomes",
                "generated_at": datetime.now().isoformat(),
                "foundry_model": self.config.deployment_name,
                "confidence_level": "high"
            }
            
        except Exception as e:
            return {
                "error": f"Prediction failed: {str(e)}",
                "fallback_prediction": "Positive growth trajectory expected based on current trends"
            }
    
    async def _call_foundry_api(self, prompt: str, max_tokens: int = 500) -> Dict[str, Any]:
        """Make API call to Microsoft Foundry"""
        
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.config.api_key}",
            "api-key": self.config.api_key
        }
        
        payload = {
            "messages": [
                {
                    "role": "system",
                    "content": "You are a Microsoft Foundry AI assistant specialized in business intelligence and enterprise analytics."
                },
                {
                    "role": "user", 
                    "content": prompt
                }
            ],
            "max_tokens": max_tokens,
            "temperature": 0.3,
            "top_p": 0.9
        }
        
        url = f"{self.base_url}/chat/completions?api-version={self.config.api_version}"
        
        async with self.client as client:
            response = await client.post(url, headers=headers, json=payload, timeout=30.0)
            response.raise_for_status()
            return response.json()
    
    def _generate_fallback_insights(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate fallback insights when Foundry API is unavailable"""
        
        revenue = data.get("revenue", {}).get("total", 0)
        growth_rate = data.get("metrics", {}).get("growth_rate", 0)
        
        return {
            "key_findings": [
                f"Revenue of ${revenue:,.2f} shows {'strong' if growth_rate > 10 else 'moderate'} performance",
                f"Growth rate of {growth_rate}% {'exceeds' if growth_rate > 8 else 'meets'} industry benchmarks",
                "Customer acquisition trends indicate positive market reception"
            ],
            "recommendations": [
                "Increase marketing investment in high-performing channels",
                "Focus on customer retention and lifetime value optimization",
                "Expand into adjacent market segments"
            ],
            "confidence": 0.75,
            "source": "fallback_analysis"
        }
    
    async def close(self):
        """Close the HTTP client"""
        await self.client.aclose()

# Factory function to create Foundry client
def create_foundry_client() -> MicrosoftFoundryClient:
    """Create Microsoft Foundry client with configuration"""
    
    config = FoundryConfig(
        endpoint=os.getenv("FOUNDRY_ENDPOINT", "https://your-foundry-endpoint.openai.azure.com"),
        api_key=os.getenv("FOUNDRY_API_KEY", "your-foundry-api-key"),
        deployment_name=os.getenv("FOUNDRY_DEPLOYMENT_NAME", "gpt-4-foundry")
    )
    
    return MicrosoftFoundryClient(config)