import asyncio
import json
import websockets
import uuid
from typing import Dict, Any, Optional, Callable
from datetime import datetime
from dataclasses import dataclass

@dataclass
class MCPClientConfig:
    agent_id: str
    agent_type: str
    server_url: str = "ws://localhost:8765"
    auto_reconnect: bool = True
    reconnect_delay: int = 5

class AzureMCPClient:
    def __init__(self, config: MCPClientConfig):
        self.config = config
        self.websocket: Optional[websockets.WebSocketClientProtocol] = None
        self.connected = False
        self.message_handlers: Dict[str, Callable] = {}
        self.pending_responses: Dict[str, asyncio.Future] = {}
        
        # Register default handlers
        self.register_handler("agent.connected", self._handle_agent_connected)
        self.register_handler("agent.disconnected", self._handle_agent_disconnected)
        self.register_handler("agent.broadcast", self._handle_broadcast_message)
        self.register_handler("agent.direct_message", self._handle_direct_message)
    
    def register_handler(self, method: str, handler: Callable):
        """Register a message handler for notifications"""
        self.message_handlers[method] = handler
    
    async def connect(self):
        """Connect to the Azure MCP server"""
        try:
            print(f"Connecting to Azure MCP Server: {self.config.server_url}")
            self.websocket = await websockets.connect(self.config.server_url)
            self.connected = True
            
            # Start message listener
            asyncio.create_task(self._message_listener())
            
            # Register with server
            await self._register_agent()
            
            print(f"Agent {self.config.agent_id} connected successfully")
            
        except Exception as e:
            print(f"Failed to connect to MCP server: {e}")
            if self.config.auto_reconnect:
                await asyncio.sleep(self.config.reconnect_delay)
                await self.connect()
    
    async def disconnect(self):
        """Disconnect from the MCP server"""
        if self.websocket and self.connected:
            await self.websocket.close()
            self.connected = False
            print(f"Agent {self.config.agent_id} disconnected")
    
    async def _register_agent(self):
        """Register agent with the MCP server"""
        response = await self.send_request("agent.register", {
            "agent_id": self.config.agent_id,
            "agent_type": self.config.agent_type
        })
        
        if response and response.get("result"):
            print(f"Registration successful: {response['result']}")
        else:
            print(f"Registration failed: {response}")
    
    async def send_request(self, method: str, params: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Send a request and wait for response"""
        if not self.connected or not self.websocket:
            print("Not connected to MCP server")
            return None
        
        message_id = str(uuid.uuid4())
        message = {
            "id": message_id,
            "type": "request",
            "method": method,
            "params": params,
            "timestamp": datetime.now().isoformat(),
            "source_agent": self.config.agent_id
        }
        
        # Create future for response
        future = asyncio.Future()
        self.pending_responses[message_id] = future
        
        try:
            await self.websocket.send(json.dumps(message))
            
            # Wait for response with timeout
            response = await asyncio.wait_for(future, timeout=30.0)
            return response
            
        except asyncio.TimeoutError:
            print(f"Request timeout for method: {method}")
            return None
        except Exception as e:
            print(f"Error sending request: {e}")
            return None
        finally:
            # Clean up pending response
            if message_id in self.pending_responses:
                del self.pending_responses[message_id]
    
    async def send_notification(self, method: str, params: Dict[str, Any]):
        """Send a notification (no response expected)"""
        if not self.connected or not self.websocket:
            print("Not connected to MCP server")
            return
        
        message = {
            "id": str(uuid.uuid4()),
            "type": "notification",
            "method": method,
            "params": params,
            "timestamp": datetime.now().isoformat(),
            "source_agent": self.config.agent_id
        }
        
        try:
            await self.websocket.send(json.dumps(message))
        except Exception as e:
            print(f"Error sending notification: {e}")
    
    async def broadcast_message(self, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Broadcast message to all agents"""
        return await self.send_request("agent.broadcast", {"data": data})
    
    async def send_direct_message(self, target_agent: str, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Send direct message to specific agent"""
        return await self.send_request("agent.direct_message", {
            "target_agent": target_agent,
            "data": data
        })
    
    async def request_data(self, data_type: str, filters: Dict[str, Any] = None) -> Optional[Dict[str, Any]]:
        """Request data from the MCP server"""
        return await self.send_request("data.request", {
            "data_type": data_type,
            "filters": filters or {}
        })
    
    async def request_analysis(self, analysis_type: str, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Request analysis from other agents"""
        return await self.send_request("analysis.request", {
            "analysis_type": analysis_type,
            "data": data
        })
    
    async def request_insights(self, context: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Request insights from insight agents"""
        return await self.send_request("insight.request", {
            "context": context
        })
    
    async def _message_listener(self):
        """Listen for incoming messages"""
        try:
            async for message in self.websocket:
                await self._handle_message(json.loads(message))
        except websockets.exceptions.ConnectionClosed:
            self.connected = False
            print(f"Connection lost for agent {self.config.agent_id}")
            
            if self.config.auto_reconnect:
                await asyncio.sleep(self.config.reconnect_delay)
                await self.connect()
        except Exception as e:
            print(f"Error in message listener: {e}")
    
    async def _handle_message(self, message: Dict[str, Any]):
        """Handle incoming message"""
        message_type = message.get("type")
        
        if message_type == "response":
            await self._handle_response(message)
        elif message_type == "notification":
            await self._handle_notification(message)
        elif message_type == "error":
            await self._handle_error(message)
    
    async def _handle_response(self, message: Dict[str, Any]):
        """Handle response message"""
        message_id = message.get("id")
        
        if message_id in self.pending_responses:
            future = self.pending_responses[message_id]
            if not future.done():
                future.set_result(message)
    
    async def _handle_notification(self, message: Dict[str, Any]):
        """Handle notification message"""
        method = message.get("method")
        params = message.get("params", {})
        
        handler = self.message_handlers.get(method)
        if handler:
            try:
                await handler(params)
            except Exception as e:
                print(f"Error in notification handler for {method}: {e}")
    
    async def _handle_error(self, message: Dict[str, Any]):
        """Handle error message"""
        error = message.get("error")
        message_id = message.get("id")
        
        print(f"MCP Error: {error}")
        
        if message_id in self.pending_responses:
            future = self.pending_responses[message_id]
            if not future.done():
                future.set_result({"error": error})
    
    # Default notification handlers
    async def _handle_agent_connected(self, params: Dict[str, Any]):
        """Handle agent connected notification"""
        agent_id = params.get("agent_id")
        agent_type = params.get("agent_type")
        print(f"Agent connected: {agent_id} ({agent_type})")
    
    async def _handle_agent_disconnected(self, params: Dict[str, Any]):
        """Handle agent disconnected notification"""
        agent_id = params.get("agent_id")
        print(f"Agent disconnected: {agent_id}")
    
    async def _handle_broadcast_message(self, params: Dict[str, Any]):
        """Handle broadcast message"""
        source_agent = params.get("source_agent")
        data = params.get("data", {})
        print(f"Broadcast from {source_agent}: {data}")
    
    async def _handle_direct_message(self, params: Dict[str, Any]):
        """Handle direct message"""
        source_agent = params.get("source_agent")
        data = params.get("data", {})
        print(f"Direct message from {source_agent}: {data}")

# Helper function to create MCP client
def create_mcp_client(agent_id: str, agent_type: str, server_url: str = "ws://localhost:8765") -> AzureMCPClient:
    """Create and return an MCP client"""
    config = MCPClientConfig(
        agent_id=agent_id,
        agent_type=agent_type,
        server_url=server_url
    )
    return AzureMCPClient(config)