#!/bin/bash

# Quick Start Script for URL Shortener
# This script helps you get started quickly with Docker deployment

set -e

echo "🚀 URL Shortener - Quick Start"
echo "================================"
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    echo "   Visit: https://docs.docker.com/get-docker/"
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null && ! docker compose version &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

echo "✅ Docker is installed"
echo ""

# Ask user what they want to do
echo "What would you like to do?"
echo "1) Start all services (development mode)"
echo "2) Start all services in background"
echo "3) Stop all services"
echo "4) View logs"
echo "5) Rebuild and start"
echo "6) Clean everything (⚠️ removes data)"
echo ""
read -p "Enter choice [1-6]: " choice

case $choice in
    1)
        echo ""
        echo "🚀 Starting all services in development mode..."
        echo "   Frontend: http://localhost:3000"
        echo "   Backend:  http://localhost:8000"
        echo "   API Docs: http://localhost:8000/docs"
        echo ""
        echo "Press Ctrl+C to stop"
        echo ""
        docker-compose up
        ;;
    2)
        echo ""
        echo "🚀 Starting all services in background..."
        docker-compose up -d
        echo ""
        echo "✅ Services started!"
        echo "   Frontend: http://localhost:3000"
        echo "   Backend:  http://localhost:8000"
        echo "   API Docs: http://localhost:8000/docs"
        echo ""
        echo "View logs: docker-compose logs -f"
        echo "Stop: docker-compose down"
        ;;
    3)
        echo ""
        echo "🛑 Stopping all services..."
        docker-compose down
        echo "✅ Services stopped"
        ;;
    4)
        echo ""
        echo "📋 Showing logs (Press Ctrl+C to exit)..."
        docker-compose logs -f
        ;;
    5)
        echo ""
        echo "🔨 Rebuilding and starting services..."
        docker-compose up --build -d
        echo "✅ Rebuild complete!"
        ;;
    6)
        echo ""
        echo "⚠️  WARNING: This will remove all containers, volumes, and data!"
        read -p "Are you sure? (yes/no): " confirm
        if [ "$confirm" = "yes" ]; then
            docker-compose down -v
            docker system prune -f
            echo "✅ Cleanup complete"
        else
            echo "❌ Cancelled"
        fi
        ;;
    *)
        echo "❌ Invalid choice"
        exit 1
        ;;
esac

