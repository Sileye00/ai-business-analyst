#!/bin/bash

# Azure deployment script for AI Business Analyst

echo "🚀 Deploying AI Business Analyst to Azure..."

# Variables
RESOURCE_GROUP="ai-business-analyst-rg"
LOCATION="eastus"
ACR_NAME="aibusinessanalyst"
CONTAINER_APP_ENV="ai-analyst-env"
BACKEND_APP="ai-analyst-backend"
FRONTEND_APP="ai-analyst-frontend"

# Login to Azure
echo "📝 Logging into Azure..."
az login

# Create resource group
echo "📦 Creating resource group..."
az group create --name $RESOURCE_GROUP --location $LOCATION

# Create Azure Container Registry
echo "🐳 Creating Azure Container Registry..."
az acr create --resource-group $RESOURCE_GROUP --name $ACR_NAME --sku Basic --admin-enabled true

# Build and push backend image
echo "🔨 Building backend Docker image..."
az acr build --registry $ACR_NAME --image ai-business-analyst-backend:latest --file Dockerfile .

# Create Container Apps environment
echo "🌐 Creating Container Apps environment..."
az containerapp env create --name $CONTAINER_APP_ENV --resource-group $RESOURCE_GROUP --location $LOCATION

# Deploy backend
echo "🚀 Deploying backend..."
az containerapp create \
  --name $BACKEND_APP \
  --resource-group $RESOURCE_GROUP \
  --environment $CONTAINER_APP_ENV \
  --image $ACR_NAME.azurecr.io/ai-business-analyst-backend:latest \
  --target-port 8002 \
  --ingress external \
  --registry-server $ACR_NAME.azurecr.io \
  --cpu 0.5 --memory 1.0Gi

# Get backend URL
BACKEND_URL=$(az containerapp show --name $BACKEND_APP --resource-group $RESOURCE_GROUP --query properties.configuration.ingress.fqdn -o tsv)
echo "✅ Backend deployed at: https://$BACKEND_URL"

# Deploy frontend to Azure Static Web Apps
echo "🎨 Deploying frontend..."
cd frontend
az staticwebapp create \
  --name $FRONTEND_APP \
  --resource-group $RESOURCE_GROUP \
  --location $LOCATION

echo "✅ Deployment complete!"
echo "Backend: https://$BACKEND_URL"
echo "Frontend: Check Azure Portal for Static Web App URL"
