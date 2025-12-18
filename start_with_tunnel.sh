#!/bin/bash

echo "🚀 Starting FastAPI + Ngrok Tunnel for Hugging Face Backend..."
echo ""

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Get script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Activate virtual environment
VENV_PATH="../.venv/bin/activate"
if [ -f "$VENV_PATH" ]; then
    echo -e "${BLUE}📦 Activating virtual environment...${NC}"
    source "$VENV_PATH"
else
    echo -e "${YELLOW}⚠️  Virtual environment not found at $VENV_PATH${NC}"
    echo "Please create venv first: python3 -m venv ../.venv"
    exit 1
fi

# Kill existing ngrok and FastAPI processes
echo -e "${BLUE}🧹 Cleaning up old processes...${NC}"
pkill -f "ngrok http" 2>/dev/null
pkill -f "fastapi_app.py" 2>/dev/null
sleep 2

# Start FastAPI in background (WITHOUT pyngrok, just uvicorn)
echo -e "${BLUE}🤖 Starting FastAPI with Hugging Face SmolLM2...${NC}"
export USE_NGROK=false  # Disable pyngrok
python fastapi_app.py > fastapi.log 2>&1 &
FASTAPI_PID=$!

# Wait for FastAPI to start
echo -e "${YELLOW}⏳ Waiting for FastAPI to initialize (loading model ~3.4GB)...${NC}"
sleep 5

# Check if FastAPI started successfully
if ! ps -p $FASTAPI_PID > /dev/null; then
    echo -e "${YELLOW}⚠️  FastAPI failed to start. Check fastapi.log${NC}"
    cat fastapi.log
    exit 1
fi

# Wait a bit more for model to load
for i in {1..15}; do
    if grep -q "Model loaded" fastapi.log 2>/dev/null; then
        echo -e "${GREEN}✅ Model loaded successfully!${NC}"
        break
    fi
    echo -n "."
    sleep 1
done
echo ""

# Start ngrok tunnel
echo -e "${BLUE}🌐 Starting ngrok tunnel on port 8000...${NC}"
ngrok http 8000 > ngrok.log 2>&1 &
NGROK_PID=$!

# Wait for ngrok to create tunnel
sleep 3

# Get public URL
PUBLIC_URL=$(curl -s http://localhost:4040/api/tunnels | grep -o '"public_url":"https://[^"]*' | grep -o 'https://[^"]*' | head -n1)

echo ""
echo "═══════════════════════════════════════════════════════════════"
echo -e "${GREEN}✅ FastAPI + Ngrok Tunnel is RUNNING!${NC}"
echo "═══════════════════════════════════════════════════════════════"
echo ""
echo -e "🤖 ${BLUE}FastAPI Backend (Hugging Face SmolLM2-1.7B-Instruct):${NC}"
echo -e "   Local:  http://localhost:8000"
echo -e "   Docs:   http://localhost:8000/docs"
echo ""
echo -e "🌐 ${GREEN}Public URL (accessible from anywhere):${NC}"
echo -e "   Tunnel: ${PUBLIC_URL}"
echo -e "   Docs:   ${PUBLIC_URL}/docs"
echo ""
echo -e "📊 ${BLUE}Ngrok Dashboard:${NC}"
echo -e "   http://localhost:4040"
echo ""
echo "═══════════════════════════════════════════════════════════════"
echo ""
echo -e "${YELLOW}Press Ctrl+C to stop both servers${NC}"
echo ""

# Save PIDs to file for cleanup
echo "$FASTAPI_PID" > .pids
echo "$NGROK_PID" >> .pids

# Trap Ctrl+C to cleanup
trap cleanup INT

cleanup() {
    echo ""
    echo -e "${BLUE}🛑 Stopping servers...${NC}"
    kill $FASTAPI_PID 2>/dev/null
    kill $NGROK_PID 2>/dev/null
    pkill -f "ngrok http" 2>/dev/null
    pkill -f "fastapi_app.py" 2>/dev/null
    rm -f .pids fastapi.log ngrok.log
    echo -e "${GREEN}✅ Cleanup complete${NC}"
    exit 0
}

# Keep script running
tail -f fastapi.log &
wait $FASTAPI_PID
