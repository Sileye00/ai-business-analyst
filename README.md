# AI Business Analyst Agent System

**Microsoft AI Dev Days Hackathon 2026**

An intelligent multi-agent system that provides real-time business intelligence, automated insights, and executive reporting for SMBs using Microsoft AI Platform technologies.

![Dashboard](https://img.shields.io/badge/Status-Active-success)
![Agents](https://img.shields.io/badge/Agents-4-blue)
![Platform](https://img.shields.io/badge/Platform-Microsoft%20AI-purple)

## 🎯 Problem Statement

Small and medium businesses struggle with:
- Manual data analysis across multiple platforms
- Delayed business insights
- Lack of AI-powered decision support
- Complex reporting processes

## 💡 Solution

AI Business Analyst System uses 4 specialized AI agents to automatically:
- Ingest data from multiple business sources
- Analyze trends and patterns
- Generate actionable insights
- Create executive reports

## 🏗️ Architecture

![Architecture Diagram](ARCHITECTURE.md)

### Multi-Agent System
1. **Data Ingestion Agent** - Connects to business APIs (Stripe, Shopify, etc.)
2. **Analysis Agent** - Performs trend analysis and forecasting
3. **Insight Agent** - Generates AI-powered recommendations
4. **Reporting Agent** - Creates executive dashboards

### Technology Stack
- **Microsoft Agent Framework** - Multi-agent orchestration
- **Azure MCP** - Real-time agent communication
- **Microsoft Foundry** - Enterprise AI capabilities
- **GitHub Copilot Agent Mode** - Code generation and automation
- **FastAPI** - Backend API
- **Next.js** - Frontend dashboard
- **Docker** - Containerization

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- Docker (optional)

### Installation

1. **Clone repository**
```bash
git clone https://github.com/Sileye00/ai-business-analyst.git
cd ai-business-analyst
```

2. **Setup Backend**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r backend/requirements.txt
cd backend && python3 main.py
```

3. **Setup Frontend**
```bash
cd frontend
npm install
npm run dev
```

4. **Access Application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8002
- API Docs: http://localhost:8002/docs

## 🐳 Docker Deployment

```bash
# Build image
docker build -t ai-business-analyst-backend .

# Run container
docker run -p 8002:8002 ai-business-analyst-backend
```

## 📊 Features

### Real-Time Dashboard
- Revenue metrics with growth indicators
- Customer analytics
- Order tracking
- Interactive charts

### AI-Powered Insights
- Automated trend detection
- Business recommendations
- Risk assessment
- Opportunity identification

### Multi-Agent Coordination
- Real-time agent communication via Azure MCP
- Distributed task processing
- Scalable architecture

### API Endpoints

**Business Intelligence**
- `GET /metrics/sample` - Sample business metrics
- `GET /quickinsights` - Quick AI insights
- `POST /analyze` - Full analysis pipeline
- `POST /generate-report` - Custom reports

**Azure MCP**
- `GET /mcp/status` - MCP server status
- `POST /mcp/broadcast` - Broadcast to agents
- `GET /mcp/demo` - MCP workflow demo

**Microsoft Foundry**
- `GET /foundry/status` - Foundry integration status
- `POST /foundry/insights` - AI insights generation
- `GET /foundry/demo` - Foundry capabilities

**GitHub Copilot**
- `GET /copilot/status` - Copilot status
- `POST /copilot/generate` - Code generation
- `POST /copilot/analyze` - Code analysis

## 🎥 Demo Video

[Link to 2-minute demo video]

## 📸 Screenshots

### Dashboard
![Dashboard Screenshot](screenshots/dashboard.png)

### AI Insights
![Insights Screenshot](screenshots/insights.png)

### API Documentation
![API Docs Screenshot](screenshots/api-docs.png)

## 🏆 Hackathon Requirements

✅ **Microsoft Agent Framework** - 4 specialized agents

✅ **Azure MCP** - Real-time agent communication

✅ **Microsoft Foundry** - Enterprise AI integration

✅ **GitHub Copilot Agent Mode** - Development automation

✅ **Multi-agent orchestration** - Coordinated workflows

✅ **Production-ready** - Docker containerization

## 🔮 Future Enhancements

- Real business API integrations (Stripe, Shopify, QuickBooks)
- Advanced ML models for forecasting
- Natural language query interface
- Mobile application
- Multi-tenant support

## 📝 License

MIT License

## 👥 Team

Solo Developer - Built for Microsoft AI Dev Days Hackathon 2026

## 🙏 Acknowledgments

- Microsoft AI Platform Team
- Azure MCP Documentation
- Microsoft Foundry Community
