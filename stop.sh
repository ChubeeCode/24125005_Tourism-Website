#!/usr/bin/env bash
# Stop script for Travel Website services

echo "🛑 Stopping Travel Website services..."

# Stop Flask
if [ -f ".flask.pid" ]; then
    FLASK_PID=$(cat .flask.pid)
    kill $FLASK_PID 2>/dev/null && echo "   ✅ Flask stopped (PID: $FLASK_PID)"
    rm .flask.pid
fi

# Stop FastAPI
if [ -f ".fastapi.pid" ]; then
    FASTAPI_PID=$(cat .fastapi.pid)
    kill $FASTAPI_PID 2>/dev/null && echo "   ✅ FastAPI stopped (PID: $FASTAPI_PID)"
    rm .fastapi.pid
fi

# Stop Tunnel
if [ -f ".tunnel.pid" ]; then
    TUNNEL_PID=$(cat .tunnel.pid)
    kill $TUNNEL_PID 2>/dev/null && echo "   ✅ Tunnel stopped (PID: $TUNNEL_PID)"
    rm .tunnel.pid
fi

# Kill any remaining processes
pkill -f "python app.py" 2>/dev/null
pkill -f "python fastapi_app.py" 2>/dev/null
pkill -f "tunnel_manager.py" 2>/dev/null

echo "✅ All services stopped"
