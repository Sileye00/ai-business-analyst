import asyncio
import httpx
from typing import Dict, List, Any
from .base_agent import BaseAgent, AgentMessage, AgentResponse
from .azure_mcp_client import create_mcp_client, AzureMCPClient
import json
import asyncio

class DataIngestionAgent(BaseAgent):
    def __init__(self):
        super().__init__("data_ingestion", "Connects to business APIs and ingests data")
        self.supported_sources = ["stripe", "shopify", "sample_data"]
        self.mcp_client = None
        
    async def initialize_mcp(self):
        """Initialize MCP connection"""
        self.mcp_client = create_mcp_client(
            agent_id="data_ingestion_agent",
            agent_type="data_collector"
        )
        await self.mcp_client.connect()
    
    async def process(self, message: AgentMessage) -> AgentResponse:
        try:
            if message.message_type == "fetch_data":
                data_source = message.metadata.get("source", "sample_data")
                return await self.fetch_business_data(data_source)
            elif message.message_type == "list_sources":
                return AgentResponse(True, self.supported_sources, "Available data sources", self.agent_id)
            else:
                return AgentResponse(False, None, f"Unknown message type: {message.message_type}", self.agent_id)
        except Exception as e:
            return AgentResponse(False, None, f"Error processing message: {str(e)}", self.agent_id)
    
    async def fetch_business_data(self, source: str) -> AgentResponse:
        if source == "sample_data":
            return await self.get_sample_data()
        elif source == "stripe":
            return await self.fetch_stripe_data()
        elif source == "shopify":
            return await self.fetch_shopify_data()
        else:
            return AgentResponse(False, None, f"Unsupported data source: {source}", self.agent_id)
    
    async def get_sample_data(self) -> AgentResponse:
        # Sample business data for demo
        sample_data = {
            "revenue": {
                "total": 125000.50,
                "monthly": [
                    {"month": "Jan", "amount": 28000},
                    {"month": "Feb", "amount": 32000},
                    {"month": "Mar", "amount": 35000},
                    {"month": "Apr", "amount": 30000}
                ]
            },
            "orders": {
                "total": 1250,
                "daily_average": 42,
                "top_products": [
                    {"name": "Product A", "sales": 450},
                    {"name": "Product B", "sales": 320},
                    {"name": "Product C", "sales": 280}
                ]
            },
            "customers": {
                "total": 890,
                "new_this_month": 67,
                "retention_rate": 0.78,
                "segments": {
                    "premium": 120,
                    "regular": 650,
                    "new": 120
                }
            },
            "metrics": {
                "growth_rate": 12.5,
                "churn_rate": 0.05,
                "avg_order_value": 100.0,
                "customer_lifetime_value": 850.0
            }
        }
        
        # Broadcast data to other agents via MCP
        if self.mcp_client and self.mcp_client.connected:
            await self.mcp_client.broadcast_message({
                "event": "data_ingested",
                "source": "sample_data",
                "data": sample_data,
                "agent": "data_ingestion"
            })
        
        return AgentResponse(True, sample_data, "Sample business data retrieved", self.agent_id)
    
    async def fetch_stripe_data(self) -> AgentResponse:
        # Placeholder for Stripe API integration
        try:
            async with httpx.AsyncClient() as client:
                # Mock Stripe API call
                mock_data = {
                    "revenue": 98500.75,
                    "transactions": 856,
                    "customers": 432,
                    "source": "stripe_api"
                }
                return AgentResponse(True, mock_data, "Stripe data retrieved", self.agent_id)
        except Exception as e:
            return AgentResponse(False, None, f"Stripe API error: {str(e)}", self.agent_id)
    
    async def fetch_shopify_data(self) -> AgentResponse:
        # Placeholder for Shopify API integration
        try:
            async with httpx.AsyncClient() as client:
                # Mock Shopify API call
                mock_data = {
                    "products": 45,
                    "orders": 234,
                    "inventory_value": 45000,
                    "source": "shopify_api"
                }
                return AgentResponse(True, mock_data, "Shopify data retrieved", self.agent_id)
        except Exception as e:
            return AgentResponse(False, None, f"Shopify API error: {str(e)}", self.agent_id)