# Azure Deployment Guide

## Prerequisites
- Azure account with active subscription
- Azure CLI installed: `brew install azure-cli`
- Docker installed (optional for local testing)

## Quick Deploy

```bash
# Make script executable
chmod +x deploy-azure.sh

# Run deployment
./deploy-azure.sh
```

## Manual Deployment Steps

### 1. Install Azure CLI
```bash
brew install azure-cli
az --version
```

### 2. Login to Azure
```bash
az login
```

### 3. Create Resources
```bash
# Set variables
RESOURCE_GROUP="ai-business-analyst-rg"
LOCATION="eastus"
ACR_NAME="aibusinessanalyst"

# Create resource group
az group create --name $RESOURCE_GROUP --location $LOCATION

# Create container registry
az acr create --resource-group $RESOURCE_GROUP --name $ACR_NAME --sku Basic --admin-enabled true
```

### 4. Build and Deploy Backend
```bash
# Build image
az acr build --registry $ACR_NAME --image ai-business-analyst-backend:latest --file Dockerfile .

# Create Container Apps environment
az containerapp env create --name ai-analyst-env --resource-group $RESOURCE_GROUP --location $LOCATION

# Deploy backend
az containerapp create \
  --name ai-analyst-backend \
  --resource-group $RESOURCE_GROUP \
  --environment ai-analyst-env \
  --image $ACR_NAME.azurecr.io/ai-business-analyst-backend:latest \
  --target-port 8002 \
  --ingress external \
  --cpu 0.5 --memory 1.0Gi
```

### 5. Deploy Frontend
```bash
cd frontend
az staticwebapp create \
  --name ai-analyst-frontend \
  --resource-group $RESOURCE_GROUP \
  --location $LOCATION
```

## Estimated Costs
- Container Apps: ~$15-30/month
- Container Registry: ~$5/month
- Static Web Apps: Free tier available

## Cleanup
```bash
az group delete --name ai-business-analyst-rg --yes
```
