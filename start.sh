#!/usr/bin/env bash
# Start script for Travel Website with AI Backend

echo "🚀 Starting Travel Website with AI Backend"
echo "=========================================="

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source .venv/bin/activate

# Install/update dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Check for .env file
if [ ! -f ".env" ]; then
    echo "⚠️  No .env file found. Creating from template..."
    cp .env.example .env
    echo "📝 Please edit .env file and add your Hugging Face API key!"
    echo "   Get it from: https://huggingface.co/settings/tokens"
fi

# Start FastAPI backend in background
echo ""
echo "🤖 Starting FastAPI AI Backend on port 8000..."
python fastapi_app.py &
FASTAPI_PID=$!
echo "   PID: $FASTAPI_PID"

# Wait for FastAPI to start
sleep 3

# Start tunnel service
echo ""
echo "🌐 Starting tunnel service..."
echo "   Choose your tunnel service:"
echo "   1) ngrok (recommended)"
echo "   2) pinggy.io"
echo "   3) Skip tunnel (local only)"
read -p "Enter choice (1-3): " tunnel_choice

case $tunnel_choice in
    1)
        echo "🚇 Starting ngrok..."
        python tunnel_manager.py --service ngrok --port 8000 &
        TUNNEL_PID=$!
        sleep 5
        echo ""
        echo "✅ Ngrok started! Check http://127.0.0.1:4040 for public URL"
        ;;
    2)
        echo "🚇 Starting pinggy.io..."
        python tunnel_manager.py --service pinggy --port 8000 &
        TUNNEL_PID=$!
        ;;
    3)
        echo "⏭️  Skipping tunnel. AI Backend available at: http://localhost:8000"
        TUNNEL_PID=""
        ;;
esac

# Start Flask frontend
echo ""
echo "🌟 Starting Flask Frontend on port 5000..."
python app.py &
FLASK_PID=$!

echo ""
echo "================================"
echo "✅ All services started!"
echo "================================"
echo ""
echo "📱 Frontend: http://localhost:5000"
echo "🤖 AI Backend: http://localhost:8000"
echo "📊 API Docs: http://localhost:8000/docs"
echo ""
echo "⚙️  Process IDs:"
echo "   Flask: $FLASK_PID"
echo "   FastAPI: $FASTAPI_PID"
[ ! -z "$TUNNEL_PID" ] && echo "   Tunnel: $TUNNEL_PID"
echo ""
echo "🛑 To stop all services, run: ./stop.sh"
echo "   Or press Ctrl+C"
echo ""

# Save PIDs for stop script
echo $FLASK_PID > .flask.pid
echo $FASTAPI_PID > .fastapi.pid
[ ! -z "$TUNNEL_PID" ] && echo $TUNNEL_PID > .tunnel.pid

# Wait for user interrupt
trap "echo ''; echo '🛑 Stopping services...'; kill $FLASK_PID $FASTAPI_PID $TUNNEL_PID 2>/dev/null; rm -f .flask.pid .fastapi.pid .tunnel.pid; echo '✅ All services stopped'; exit 0" INT

wait
