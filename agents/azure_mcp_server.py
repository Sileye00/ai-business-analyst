import asyncio
import json
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
from enum import Enum
import websockets
import uuid
from datetime import datetime

class MCPMessageType(Enum):
    REQUEST = "request"
    RESPONSE = "response"
    NOTIFICATION = "notification"
    ERROR = "error"

@dataclass
class MCPMessage:
    id: str
    type: MCPMessageType
    method: str
    params: Dict[str, Any]
    timestamp: str
    source_agent: str
    target_agent: Optional[str] = None

@dataclass
class MCPResponse:
    id: str
    result: Any
    error: Optional[str] = None
    timestamp: str = None

class AzureMCPServer:
    def __init__(self, host: str = "localhost", port: int = 8765):
        self.host = host
        self.port = port
        self.connected_agents: Dict[str, websockets.WebSocketServerProtocol] = {}
        self.message_handlers: Dict[str, callable] = {}
        self.message_history: List[MCPMessage] = []
        
        # Register default handlers
        self.register_handler("agent.register", self._handle_agent_registration)
        self.register_handler("agent.broadcast", self._handle_broadcast)
        self.register_handler("agent.direct_message", self._handle_direct_message)
        self.register_handler("data.request", self._handle_data_request)
        self.register_handler("analysis.request", self._handle_analysis_request)
        self.register_handler("insight.request", self._handle_insight_request)
    
    def register_handler(self, method: str, handler: callable):
        """Register a message handler for a specific method"""
        self.message_handlers[method] = handler
    
    async def start_server(self):
        """Start the MCP WebSocket server"""
        print(f"Starting Azure MCP Server on {self.host}:{self.port}")
        
        async def handle_client(websocket, path):
            try:
                await self._handle_client_connection(websocket)
            except websockets.exceptions.ConnectionClosed:
                await self._handle_client_disconnect(websocket)
        
        server = await websockets.serve(handle_client, self.host, self.port)
        print("Azure MCP Server started successfully")
        return server
    
    async def _handle_client_connection(self, websocket):
        """Handle new client connection"""
        print("New agent attempting to connect...")
        
        async for message in websocket:
            try:
                data = json.loads(message)
                mcp_message = MCPMessage(**data)
                
                # Store message in history
                self.message_history.append(mcp_message)
                
                # Route message to appropriate handler
                await self._route_message(mcp_message, websocket)
                
            except json.JSONDecodeError:
                await self._send_error(websocket, "Invalid JSON format")
            except Exception as e:
                await self._send_error(websocket, f"Message processing error: {str(e)}")
    
    async def _handle_client_disconnect(self, websocket):
        """Handle client disconnection"""
        # Find and remove disconnected agent
        agent_to_remove = None
        for agent_id, ws in self.connected_agents.items():
            if ws == websocket:
                agent_to_remove = agent_id
                break
        
        if agent_to_remove:
            del self.connected_agents[agent_to_remove]
            print(f"Agent {agent_to_remove} disconnected")
            
            # Notify other agents
            await self._broadcast_notification("agent.disconnected", {
                "agent_id": agent_to_remove,
                "timestamp": datetime.now().isoformat()
            })
    
    async def _route_message(self, message: MCPMessage, websocket):
        """Route message to appropriate handler"""
        handler = self.message_handlers.get(message.method)
        
        if handler:
            try:
                result = await handler(message, websocket)
                
                # Send response back to sender
                response = MCPResponse(
                    id=message.id,
                    result=result,
                    timestamp=datetime.now().isoformat()
                )
                await self._send_response(websocket, response)
                
            except Exception as e:
                await self._send_error(websocket, f"Handler error: {str(e)}", message.id)
        else:
            await self._send_error(websocket, f"Unknown method: {message.method}", message.id)
    
    async def _handle_agent_registration(self, message: MCPMessage, websocket):
        """Handle agent registration"""
        agent_id = message.params.get("agent_id")
        agent_type = message.params.get("agent_type", "unknown")
        
        if not agent_id:
            raise ValueError("agent_id is required for registration")
        
        # Register the agent
        self.connected_agents[agent_id] = websocket
        
        print(f"Agent registered: {agent_id} ({agent_type})")
        
        # Notify other agents about new connection
        await self._broadcast_notification("agent.connected", {
            "agent_id": agent_id,
            "agent_type": agent_type,
            "timestamp": datetime.now().isoformat()
        }, exclude_agent=agent_id)
        
        return {
            "status": "registered",
            "agent_id": agent_id,
            "connected_agents": list(self.connected_agents.keys())
        }
    
    async def _handle_broadcast(self, message: MCPMessage, websocket):
        """Handle broadcast message to all agents"""
        broadcast_data = message.params.get("data", {})
        
        await self._broadcast_notification("agent.broadcast", {
            "source_agent": message.source_agent,
            "data": broadcast_data,
            "timestamp": datetime.now().isoformat()
        }, exclude_agent=message.source_agent)
        
        return {"status": "broadcast_sent", "recipients": len(self.connected_agents) - 1}
    
    async def _handle_direct_message(self, message: MCPMessage, websocket):
        """Handle direct message between agents"""
        target_agent = message.params.get("target_agent")
        message_data = message.params.get("data", {})
        
        if not target_agent:
            raise ValueError("target_agent is required for direct messages")
        
        target_websocket = self.connected_agents.get(target_agent)
        if not target_websocket:
            raise ValueError(f"Target agent {target_agent} not found")
        
        # Send message to target agent
        notification = {
            "id": str(uuid.uuid4()),
            "type": "notification",
            "method": "agent.direct_message",
            "params": {
                "source_agent": message.source_agent,
                "data": message_data,
                "timestamp": datetime.now().isoformat()
            }
        }
        
        await target_websocket.send(json.dumps(notification))
        
        return {"status": "message_sent", "target_agent": target_agent}
    
    async def _handle_data_request(self, message: MCPMessage, websocket):
        """Handle data request from agents"""
        data_type = message.params.get("data_type")
        filters = message.params.get("filters", {})
        
        # Mock data response - in production, this would fetch from actual sources
        mock_data = {
            "business_metrics": {
                "revenue": 125000.50,
                "orders": 1250,
                "customers": 890,
                "growth_rate": 12.5
            },
            "timestamp": datetime.now().isoformat(),
            "source": "azure_mcp_server"
        }
        
        return {"data": mock_data, "data_type": data_type}
    
    async def _handle_analysis_request(self, message: MCPMessage, websocket):
        """Handle analysis request from agents"""
        analysis_type = message.params.get("analysis_type")
        data = message.params.get("data", {})
        
        # Mock analysis response
        analysis_result = {
            "analysis_type": analysis_type,
            "insights": [
                "Revenue trending upward with 12.5% growth",
                "Customer acquisition accelerating",
                "Seasonal patterns detected in order volume"
            ],
            "confidence_score": 0.87,
            "timestamp": datetime.now().isoformat()
        }
        
        return analysis_result
    
    async def _handle_insight_request(self, message: MCPMessage, websocket):
        """Handle insight generation request"""
        context = message.params.get("context", {})
        
        # Mock insight response
        insights = {
            "recommendations": [
                "Increase marketing spend by 15% during peak periods",
                "Implement customer retention program",
                "Optimize inventory for seasonal demand"
            ],
            "priority_actions": [
                "Focus on high-value customer segments",
                "Automate email marketing campaigns"
            ],
            "risk_factors": [
                "Market saturation in current segments",
                "Increased competition"
            ],
            "confidence_score": 0.92,
            "timestamp": datetime.now().isoformat()
        }
        
        return insights
    
    async def _broadcast_notification(self, method: str, params: Dict[str, Any], exclude_agent: str = None):
        """Broadcast notification to all connected agents"""
        notification = {
            "id": str(uuid.uuid4()),
            "type": "notification",
            "method": method,
            "params": params
        }
        
        message_json = json.dumps(notification)
        
        for agent_id, websocket in self.connected_agents.items():
            if agent_id != exclude_agent:
                try:
                    await websocket.send(message_json)
                except websockets.exceptions.ConnectionClosed:
                    # Handle disconnected agents
                    pass
    
    async def _send_response(self, websocket, response: MCPResponse):
        """Send response to specific websocket"""
        response_data = {
            "id": response.id,
            "type": "response",
            "result": response.result,
            "error": response.error,
            "timestamp": response.timestamp
        }
        
        await websocket.send(json.dumps(response_data))
    
    async def _send_error(self, websocket, error_message: str, message_id: str = None):
        """Send error response"""
        error_response = {
            "id": message_id or str(uuid.uuid4()),
            "type": "error",
            "error": error_message,
            "timestamp": datetime.now().isoformat()
        }
        
        await websocket.send(json.dumps(error_response))
    
    def get_server_stats(self):
        """Get server statistics"""
        return {
            "connected_agents": len(self.connected_agents),
            "agent_list": list(self.connected_agents.keys()),
            "total_messages": len(self.message_history),
            "server_uptime": datetime.now().isoformat()
        }

# Server startup function
async def start_mcp_server():
    """Start the Azure MCP server"""
    server = AzureMCPServer()
    websocket_server = await server.start_server()
    
    # Keep server running
    await websocket_server.wait_closed()

if __name__ == "__main__":
    asyncio.run(start_mcp_server())