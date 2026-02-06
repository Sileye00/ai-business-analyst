import asyncio
from typing import Dict, List, Any
from .base_agent import AgentOrchestrator, AgentMessage, AgentResponse
from .data_ingestion_agent import DataIngestionAgent
from .analysis_agent import AnalysisAgent
from .insight_agent import InsightAgent
from .reporting_agent import ReportingAgent

class AgentManager:
    def __init__(self):
        self.orchestrator = AgentOrchestrator()
        self.setup_agents()
    
    def setup_agents(self):
        """Initialize and register all agents"""
        # Create agent instances
        self.data_agent = DataIngestionAgent()
        self.analysis_agent = AnalysisAgent()
        self.insight_agent = InsightAgent()
        self.reporting_agent = ReportingAgent()
        
        # Register agents with orchestrator
        self.orchestrator.register_agent(self.data_agent)
        self.orchestrator.register_agent(self.analysis_agent)
        self.orchestrator.register_agent(self.insight_agent)
        self.orchestrator.register_agent(self.reporting_agent)
    
    async def run_full_analysis_pipeline(self, data_source: str = "sample_data") -> Dict[str, Any]:
        """
        Execute the complete business analysis pipeline:
        1. Data Ingestion
        2. Analysis
        3. Insight Generation
        4. Report Creation
        """
        try:
            # Step 1: Data Ingestion
            data_message = AgentMessage(
                content="Fetch business data",
                agent_id="data_ingestion",
                message_type="fetch_data",
                metadata={"source": data_source}
            )
            
            data_response = await self.orchestrator.route_message(data_message)
            if not data_response.success:
                return {"error": f"Data ingestion failed: {data_response.message}"}
            
            business_data = data_response.data
            
            # Step 2: Analysis
            analysis_message = AgentMessage(
                content="Analyze business data",
                agent_id="analysis",
                message_type="analyze_data",
                metadata={
                    "data": business_data,
                    "analysis_type": "comprehensive"
                }
            )
            
            analysis_response = await self.orchestrator.route_message(analysis_message)
            if not analysis_response.success:
                return {"error": f"Analysis failed: {analysis_response.message}"}
            
            analysis_data = analysis_response.data
            
            # Step 3: Insight Generation
            insight_message = AgentMessage(
                content="Generate business insights",
                agent_id="insight",
                message_type="generate_insights",
                metadata={
                    "analysis_data": analysis_data,
                    "business_context": {"industry": "e-commerce", "size": "SMB"}
                }
            )
            
            insight_response = await self.orchestrator.route_message(insight_message)
            if not insight_response.success:
                return {"error": f"Insight generation failed: {insight_response.message}"}
            
            insights = insight_response.data
            
            # Step 4: Report Generation
            report_message = AgentMessage(
                content="Generate executive report",
                agent_id="reporting",
                message_type="generate_report",
                metadata={
                    "report_type": "executive_summary",
                    "data": business_data,
                    "insights": insights
                }
            )
            
            report_response = await self.orchestrator.route_message(report_message)
            if not report_response.success:
                return {"error": f"Report generation failed: {report_response.message}"}
            
            # Compile final result
            pipeline_result = {
                "success": True,
                "pipeline_id": f"analysis_{asyncio.get_event_loop().time()}",
                "data_source": data_source,
                "raw_data": business_data,
                "analysis": analysis_data,
                "insights": insights,
                "report": report_response.data,
                "execution_summary": {
                    "steps_completed": 4,
                    "total_steps": 4,
                    "agents_involved": ["data_ingestion", "analysis", "insight", "reporting"]
                }
            }
            
            return pipeline_result
            
        except Exception as e:
            return {"error": f"Pipeline execution failed: {str(e)}"}
    
    async def get_quick_insights(self, data_source: str = "sample_data") -> Dict[str, Any]:
        """Get quick insights without full report generation"""
        try:
            # Get data
            data_message = AgentMessage(
                content="Fetch business data",
                agent_id="data_ingestion",
                message_type="fetch_data",
                metadata={"source": data_source}
            )
            
            data_response = await self.orchestrator.route_message(data_message)
            if not data_response.success:
                return {"error": f"Data fetch failed: {data_response.message}"}
            
            # Quick analysis
            analysis_message = AgentMessage(
                content="Quick trend analysis",
                agent_id="analysis",
                message_type="trend_analysis",
                metadata={"data": data_response.data}
            )
            
            analysis_response = await self.orchestrator.route_message(analysis_message)
            
            return {
                "success": True,
                "data": data_response.data,
                "trends": analysis_response.data if analysis_response.success else [],
                "timestamp": asyncio.get_event_loop().time()
            }
            
        except Exception as e:
            return {"error": f"Quick insights failed: {str(e)}"}
    
    async def generate_custom_report(self, report_type: str, data_source: str = "sample_data") -> Dict[str, Any]:
        """Generate a specific type of report"""
        try:
            # Get data
            data_message = AgentMessage(
                content="Fetch business data",
                agent_id="data_ingestion",
                message_type="fetch_data",
                metadata={"source": data_source}
            )
            
            data_response = await self.orchestrator.route_message(data_message)
            if not data_response.success:
                return {"error": f"Data fetch failed: {data_response.message}"}
            
            # Generate report
            report_message = AgentMessage(
                content=f"Generate {report_type} report",
                agent_id="reporting",
                message_type="generate_report",
                metadata={
                    "report_type": report_type,
                    "data": data_response.data,
                    "insights": {}  # Minimal insights for custom reports
                }
            )
            
            report_response = await self.orchestrator.route_message(report_message)
            
            return {
                "success": report_response.success,
                "report": report_response.data if report_response.success else None,
                "error": report_response.message if not report_response.success else None
            }
            
        except Exception as e:
            return {"error": f"Custom report generation failed: {str(e)}"}
    
    async def get_agent_status(self) -> Dict[str, Any]:
        """Get status of all registered agents"""
        return {
            "total_agents": len(self.orchestrator.agents),
            "registered_agents": list(self.orchestrator.agents.keys()),
            "agent_descriptions": {
                agent_id: agent.description 
                for agent_id, agent in self.orchestrator.agents.items()
            },
            "system_status": "operational"
        }
    
    async def process_agent_message(self, agent_id: str, message_type: str, content: str, metadata: Dict = None) -> AgentResponse:
        """Process a direct message to a specific agent"""
        message = AgentMessage(
            content=content,
            agent_id=agent_id,
            message_type=message_type,
            metadata=metadata or {}
        )
        
        return await self.orchestrator.route_message(message)