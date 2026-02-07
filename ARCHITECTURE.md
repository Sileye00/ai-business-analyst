# Architecture Diagram

## System Architecture

```mermaid
graph TB
    subgraph "Frontend Layer"
        UI[Next.js Dashboard<br/>localhost:3000]
    end

    subgraph "Backend Layer"
        API[FastAPI Backend<br/>localhost:8002]
    end

    subgraph "Microsoft AI Platform"
        MCP[Azure MCP<br/>Model Context Protocol<br/>Agent Communication]
        Foundry[Microsoft Foundry<br/>Enterprise AI Platform<br/>Business Intelligence]
        Copilot[GitHub Copilot Agent Mode<br/>Code Generation & Analysis]
    end

    subgraph "Multi-Agent System"
        Agent1[Data Ingestion Agent<br/>API Connectors]
        Agent2[Analysis Agent<br/>Trend Detection]
        Agent3[Insight Agent<br/>AI Recommendations]
        Agent4[Reporting Agent<br/>Dashboard Generation]
    end

    subgraph "Data Sources"
        Stripe[Stripe API<br/>Payment Data]
        Shopify[Shopify API<br/>E-commerce Data]
        Sample[Sample Data<br/>Demo Metrics]
    end

    UI -->|HTTP/REST| API
    API -->|Orchestrates| Agent1
    API -->|Orchestrates| Agent2
    API -->|Orchestrates| Agent3
    API -->|Orchestrates| Agent4

    Agent1 -->|WebSocket| MCP
    Agent2 -->|WebSocket| MCP
    Agent3 -->|WebSocket| MCP
    Agent4 -->|WebSocket| MCP

    MCP -->|Real-time Sync| Agent1
    MCP -->|Real-time Sync| Agent2
    MCP -->|Real-time Sync| Agent3
    MCP -->|Real-time Sync| Agent4

    Agent3 -->|AI Insights| Foundry
    Foundry -->|Enterprise AI| Agent3

    API -->|Code Automation| Copilot
    Copilot -->|Generated Code| API

    Agent1 -->|Ingest| Stripe
    Agent1 -->|Ingest| Shopify
    Agent1 -->|Ingest| Sample

    Agent2 -->|Analysis Results| Agent3
    Agent3 -->|Insights| Agent4
    Agent4 -->|Reports| UI

    style MCP fill:#0078D4,color:#fff
    style Foundry fill:#0078D4,color:#fff
    style Copilot fill:#0078D4,color:#fff
    style UI fill:#61DAFB,color:#000
    style API fill:#009688,color:#fff
```

## Component Details

### Frontend Layer
- **Next.js Dashboard**: React-based UI with real-time metrics visualization
- **Interactive Charts**: Revenue trends, growth indicators, KPI tracking
- **AI Insights Panel**: Multi-agent recommendations display

### Backend Layer
- **FastAPI**: High-performance REST API
- **Agent Manager**: Orchestrates multi-agent workflows
- **CORS Middleware**: Frontend-backend communication

### Microsoft AI Platform Integration

#### Azure MCP (Model Context Protocol)
- **Purpose**: Real-time agent-to-agent communication
- **Implementation**: WebSocket-based messaging
- **Features**:
  - Agent registration and discovery
  - Broadcast messaging
  - Direct agent communication
  - Request/response handling

#### Microsoft Foundry
- **Purpose**: Enterprise AI capabilities
- **Implementation**: AI-powered business intelligence
- **Features**:
  - Advanced insights generation
  - Market trend analysis
  - Executive summaries
  - Predictive analytics

#### GitHub Copilot Agent Mode
- **Purpose**: Development automation
- **Implementation**: AI code generation and analysis
- **Features**:
  - Automated code generation
  - Code quality analysis
  - Development workflow automation

### Multi-Agent System

#### 1. Data Ingestion Agent
- Connects to business APIs (Stripe, Shopify)
- Normalizes data from multiple sources
- Broadcasts updates via Azure MCP

#### 2. Analysis Agent
- Performs trend analysis
- Calculates KPIs
- Detects patterns and anomalies
- Forecasting algorithms

#### 3. Insight Agent
- Generates actionable recommendations
- Uses Microsoft Foundry for AI insights
- Risk assessment
- Opportunity identification

#### 4. Reporting Agent
- Creates executive dashboards
- Generates custom reports
- Visualizes data trends
- Exports analytics

## Data Flow

1. **Data Ingestion**: Agent 1 pulls data from business APIs
2. **MCP Broadcast**: Agent 1 notifies other agents via Azure MCP
3. **Analysis**: Agent 2 processes data and identifies trends
4. **AI Insights**: Agent 3 uses Microsoft Foundry to generate recommendations
5. **Reporting**: Agent 4 creates dashboard and reports
6. **Display**: Frontend renders real-time business intelligence

## Deployment Architecture

```mermaid
graph LR
    subgraph "Local Development"
        Dev[Developer Machine<br/>VS Code + GitHub Copilot]
    end

    subgraph "Azure Cloud"
        ACR[Azure Container Registry<br/>Docker Images]
        ACA[Azure Container Apps<br/>Backend API]
        SWA[Azure Static Web Apps<br/>Frontend]
        MCP_Cloud[Azure MCP Server<br/>Agent Communication]
    end

    subgraph "CI/CD"
        GH[GitHub Repository<br/>Version Control]
    end

    Dev -->|Push Code| GH
    GH -->|Build & Deploy| ACR
    ACR -->|Pull Image| ACA
    GH -->|Deploy| SWA
    ACA -->|Connect| MCP_Cloud
    SWA -->|API Calls| ACA

    style ACR fill:#0078D4,color:#fff
    style ACA fill:#0078D4,color:#fff
    style SWA fill:#0078D4,color:#fff
    style MCP_Cloud fill:#0078D4,color:#fff
```

## Technology Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Frontend | Next.js 14 | Modern React framework |
| Backend | FastAPI | High-performance Python API |
| Agent Framework | Microsoft Semantic Kernel | Multi-agent orchestration |
| Communication | Azure MCP | Real-time agent messaging |
| AI Platform | Microsoft Foundry | Enterprise AI capabilities |
| Development | GitHub Copilot | AI-powered coding |
| Containerization | Docker | Application packaging |
| Cloud | Azure Container Apps | Serverless containers |
| Frontend Hosting | Azure Static Web Apps | Global CDN |
| Registry | Azure Container Registry | Docker image storage |

## Security & Scalability

- **Authentication**: Azure AD integration ready
- **API Security**: CORS, rate limiting
- **Secrets Management**: Azure Key Vault integration
- **Scalability**: Auto-scaling with Azure Container Apps
- **Monitoring**: Application Insights integration ready
