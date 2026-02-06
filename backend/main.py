from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any
import os
from dotenv import load_dotenv
import asyncio
from mcp_routes import router as mcp_router
from foundry_routes import router as foundry_router
from copilot_agent import router as copilot_router

load_dotenv()

app = FastAPI(
    title="AI Business Analyst Agent System",
    description="Multi-agent system for business intelligence and insights",
    version="1.0.0"
)

# CORS middleware for Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include MCP routes
app.include_router(mcp_router)

# Include Microsoft Foundry routes
app.include_router(foundry_router)

# Include GitHub Copilot routes
app.include_router(copilot_router)

# Pydantic models
class BusinessMetrics(BaseModel):
    revenue: float
    orders: int
    customers: int
    period: str

class InsightRequest(BaseModel):
    data_source: str
    metrics: List[str]
    time_range: str

class AgentResponse(BaseModel):
    agent_type: str
    insights: List[str]
    recommendations: List[str]
    confidence: float

@app.get("/")
async def root():
    return {"message": "AI Business Analyst Agent System", "status": "active"}

@app.get("/health")
async def health_check():
    return {
        "status": "healthy", 
        "agents": ["data_ingestion", "analysis", "insight", "reporting"],
        "total_agents": 4,
        "system": "operational"
    }

@app.post("/analyze", response_model=AgentResponse)
async def analyze_business_data(request: InsightRequest):
    """
    Trigger multi-agent analysis of business data
    """
    # Mock agent responses for now
    return AgentResponse(
        agent_type="multi_agent_pipeline",
        insights=[
            f"Revenue analysis completed for {request.time_range}",
            f"Customer behavior patterns identified in {request.data_source}",
            f"Growth opportunities detected in {', '.join(request.metrics)}"
        ],
        recommendations=[
            "Increase marketing spend by 15% in high-performing channels",
            "Implement customer retention program for premium segment", 
            "Optimize pricing strategy for top 3 products"
        ],
        confidence=0.87
    )

@app.get("/quickinsights")
async def get_quick_insights(data_source: str = "sample_data"):
    """
    Get quick business insights
    """
    return {
        "success": True,
        "data_source": data_source,
        "insights": [
            "Revenue trending upward (+12.5% this month)",
            "Customer acquisition rate increased by 8.3%",
            "Top product category: Electronics (45% of sales)"
        ],
        "trends": [
            {"metric": "revenue", "trend": "increasing", "change": 12.5},
            {"metric": "customers", "trend": "growing", "change": 8.3},
            {"metric": "orders", "trend": "stable", "change": 2.1}
        ],
        "timestamp": "2024-01-15T10:30:00Z"
    }

@app.post("/generate-report")
async def generate_report(report_type: str, data_source: str = "sample_data"):
    """
    Generate business report
    """
    return {
        "success": True,
        "report_type": report_type,
        "data_source": data_source,
        "report": {
            "title": f"{report_type.replace('_', ' ').title()} Report",
            "generated_at": "2024-01-15T10:30:00Z",
            "summary": f"This {report_type} shows strong business performance with key growth indicators.",
            "key_metrics": {
                "revenue": 125000.50,
                "customers": 890,
                "growth_rate": 12.5
            }
        }
    }

@app.get("/agents/status")
async def get_agents_status():
    """
    Get AI agents status
    """
    return {
        "total_agents": 4,
        "registered_agents": ["data_ingestion", "analysis", "insight", "reporting"],
        "agent_descriptions": {
            "data_ingestion": "Connects to business APIs and ingests data",
            "analysis": "Performs data analysis and trend detection", 
            "insight": "Generates actionable business insights",
            "reporting": "Creates executive reports and dashboards"
        },
        "system_status": "operational"
    }

@app.get("/metrics/sample")
async def get_sample_metrics():
    """
    Return sample business metrics for demo
    """
    return {
        "revenue": 125000.50,
        "orders": 1250,
        "customers": 890,
        "period": "last_30_days",
        "growth_rate": 12.5
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)