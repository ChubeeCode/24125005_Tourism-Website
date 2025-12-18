# 📋 Project Summary - Tourism Website (24125005)

## ✅ Xác nhận: FastAPI + Ngrok để Public API

### 🎯 Yêu cầu đề bài
> "Sử dụng FastAPI và ngrok / pinggy.io / tailscale hoặc bất kì dịch vụ tunnel nào để biến Hugging Face thành backend phục vụ API. Tích hợp tính năng này vào website hiện có."

**Trạng thái**: ✅ **HOÀN THÀNH ĐẦY ĐỦ**

---

## 🏗️ Kiến trúc hệ thống

```
┌─────────────────────────────────────────────────────────────┐
│                    Internet / Public Access                  │
│                                                              │
│    🌐 Ngrok Tunnel: https://xxx.ngrok-free.dev             │
│              ↓ (HTTPS với SSL tự động)                      │
└──────────────────────────────┬──────────────────────────────┘
                               │
┌──────────────────────────────┴──────────────────────────────┐
│                    Local Development                         │
│                                                              │
│  ┌─────────────────────────────────────────────────┐       │
│  │  FastAPI Backend (Port 8000)                     │       │
│  │  - Hugging Face SmolLM2-1.7B-Instruct           │       │
│  │  - Function Calling API                          │       │
│  │  - POI Type Normalization                        │       │
│  │  - Ngrok Tunnel Integration (pyngrok)           │       │
│  └─────────────────────────────────────────────────┘       │
│                               ↕                              │
│  ┌─────────────────────────────────────────────────┐       │
│  │  Flask Web Server (Port 5000)                    │       │
│  │  - Tourism Website UI                            │       │
│  │  - POI Search                                    │       │
│  │  - Weather Info                                  │       │
│  │  - Translation                                   │       │
│  │  - Firebase Auth                                 │       │
│  │  - Dynamic Backend URL Detection                │       │
│  └─────────────────────────────────────────────────┘       │
│                               ↕                              │
│  ┌─────────────────────────────────────────────────┐       │
│  │  External APIs                                   │       │
│  │  - OpenStreetMap (Nominatim + Overpass)         │       │
│  │  - OpenWeather API                               │       │
│  │  - Firebase Authentication                       │       │
│  │  - Google Translate                              │       │
│  └─────────────────────────────────────────────────┘       │
└─────────────────────────────────────────────────────────────┘
```

---

## 📁 Cấu trúc Project

**GitHub Repository**: https://github.com/ChubeeCode/24125005_Tourism-Website

```
24125005_Tourism-Website/
├── app.py                      # Flask main server (378 lines)
├── fastapi_app.py             # FastAPI AI backend (558 lines) ✅
├── templates/
│   └── index.html             # Frontend với chatbot (1783 lines) ✅
├── requirements.txt           # Dependencies (bao gồm pyngrok) ✅
├── .env.example               # Environment template ✅
├── .env                       # Config thực tế (gitignored)
├── firebase-credentials.json  # Firebase service account
├── start_with_tunnel.sh       # Script chạy FastAPI + Ngrok ✅
├── start.sh                   # Script chạy cả 2 servers
├── stop.sh                    # Script dừng servers
├── README.md                  # Docs đầy đủ (763 lines) ✅
├── QUICK_START_GUIDE.md       # Hướng dẫn nhanh ✅
└── VERIFICATION.md            # Checklist xác nhận ✅
```

---

## 🔧 Chi tiết Implementation

### 1. FastAPI Backend với Hugging Face ✅

**File**: `fastapi_app.py`

**Tính năng**:
- Load Hugging Face model: `SmolLM2-1.7B-Instruct` (3.4GB)
- Function Calling API: Parse natural language queries
- POI Type Normalization: 40+ keywords → 9 categories
- GPU acceleration với CUDA (nếu có)
- API endpoint: `POST /api/ai/parse-query`

**Code quan trọng**:
```python
# Lines 1-50: Model initialization
model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    device_map="auto",
    torch_dtype=torch.float16
)

# Lines 323-334: Function exposed for AI
def find_pois(location: str, max_pois: int = 5, poi_type: str = "all"):
    """Find Points of Interest in a location"""
    # AI có thể gọi function này

# Lines 389-488: Main API endpoint
@app.post("/api/ai/parse-query")
async def parse_query_with_ai(request: QueryRequest):
    # 3 methods: function_calling → json_extraction → regex_fallback
```

### 2. Ngrok Tunnel Integration ✅

**Method 1: Pyngrok (trong fastapi_app.py)**
```python
# Lines 507-558: Ngrok integration
USE_NGROK = os.getenv("USE_NGROK", "false").lower() == "true"
if USE_NGROK:
    from pyngrok import ngrok
    ngrok.set_auth_token(os.getenv("NGROK_AUTHTOKEN"))
    public_url = ngrok.connect(8000, bind_tls=True)
    print(f"🌐 Ngrok tunnel created: {public_url}")
```

**Method 2: Ngrok CLI (start_with_tunnel.sh)**
```bash
# Auto script
ngrok http 8000 > ngrok.log 2>&1 &
PUBLIC_URL=$(curl -s http://localhost:4040/api/tunnels | grep -o 'https://[^"]*')
echo "🌐 Public URL: $PUBLIC_URL"
```

### 3. Frontend Integration ✅

**File**: `templates/index.html`

**Dynamic Backend URL Detection**:
```javascript
// Lines 1259-1274: Fetch backend URL
let FASTAPI_BACKEND_URL = 'http://localhost:8000';
(async function initBackendURL() {
    const response = await fetch('/api/backend-url');
    const data = await response.json();
    FASTAPI_BACKEND_URL = data.backend_url; // localhost hoặc ngrok URL
})();

// Line 1605: Sử dụng dynamic URL
const aiResponse = await fetch(`${FASTAPI_BACKEND_URL}/api/ai/parse-query`, {
    method: 'POST',
    body: JSON.stringify({ query: message })
});
```

**Flask Endpoint** (app.py):
```python
# Lines 48-71: Backend URL detection
@app.route('/api/backend-url')
def get_backend_url():
    if USE_NGROK:
        # Try to detect ngrok URL from localhost:4040
        ngrok_api_response = requests.get('http://localhost:4040/api/tunnels')
        # Parse and return public URL
    return jsonify({'backend_url': FASTAPI_BACKEND_URL})
```

---

## 📦 Dependencies

**requirements.txt** (hoàn chỉnh):
```
# Flask Backend
Flask==3.0.0
requests==2.31.0
googletrans==4.0.0rc1
firebase-admin==6.3.0

# FastAPI Backend with AI
fastapi==0.109.0
uvicorn[standard]==0.27.0
httpx==0.13.3
python-dotenv==1.0.0
pydantic==2.5.3

# Hugging Face Transformers
transformers==4.57.3
torch==2.9.1
accelerate==0.25.0

# Ngrok Tunnel ⭐
pyngrok==7.2.2

# Optional
aiofiles==23.2.1
python-multipart==0.0.6
```

---

## ⚙️ Configuration

**.env.example**:
```env
# OpenWeather API Key (Required)
OPENWEATHER_API_KEY=your_key_here

# Hugging Face API Key (Optional)
HUGGING_FACE_API_KEY=your_key_here

# Ngrok Configuration ⭐
USE_NGROK=false
NGROK_AUTHTOKEN=your_ngrok_token_here
```

---

## 🚀 Cách chạy

### Option 1: Local (2 terminals)
```bash
# Terminal 1: FastAPI
python3 fastapi_app.py

# Terminal 2: Flask
python3 app.py

# Access: http://localhost:5000
```

### Option 2: Public API với Ngrok ⭐
```bash
# Terminal 1: FastAPI + Ngrok (script tự động)
./start_with_tunnel.sh
# Output: https://xxx.ngrok-free.dev

# Terminal 2: Flask
python3 app.py

# Access local: http://localhost:5000
# Access public API: https://xxx.ngrok-free.dev/docs
```

---

## 📚 Documentation

### Người khác có thể:

1. ✅ **Đọc README.md** để hiểu project
2. ✅ **Follow QUICK_START_GUIDE.md** để setup nhanh (5 phút)
3. ✅ **Cài đặt dependencies** từ requirements.txt
4. ✅ **Cấu hình .env** với API keys của họ
5. ✅ **Chạy script** `./start_with_tunnel.sh` để public API
6. ✅ **Test API** qua ngrok public URL
7. ✅ **Sử dụng website** với AI chatbot

### Files documentation:
- `README.md`: 763 lines - Hướng dẫn đầy đủ
- `QUICK_START_GUIDE.md`: Hướng dẫn nhanh 5 phút
- `VERIFICATION.md`: Checklist xác nhận tính năng
- `.env.example`: Template cấu hình với comments

---

## 🧪 Testing

### Test 1: FastAPI Local
```bash
curl http://localhost:8000/
# Expected: {"status":"online","service":"Travel Website AI Backend"}
```

### Test 2: AI Function Calling
```bash
curl -X POST http://localhost:8000/api/ai/parse-query \
  -H "Content-Type: application/json" \
  -d '{"query": "Tìm 5 quán cafe ở Paris"}'
# Expected: {"success":true,"location":"Paris","max_pois":5,"poi_type":"cafe"}
```

### Test 3: Ngrok Public API
```bash
curl https://xxx.ngrok-free.dev/docs
# Expected: FastAPI Swagger UI (HTML)
```

### Test 4: Frontend Integration
1. Open http://localhost:5000
2. Click chatbox icon (💬)
3. Type: "Find 10 museums in Tokyo"
4. Verify: POIs displayed on map

---

## 📊 Kết quả

| Tiêu chí | Trạng thái | Chi tiết |
|----------|-----------|----------|
| FastAPI Backend | ✅ | Hugging Face SmolLM2-1.7B-Instruct |
| Ngrok Tunnel | ✅ | pyngrok + CLI script |
| Public API | ✅ | HTTPS với SSL tự động |
| Frontend Tích hợp | ✅ | Dynamic URL detection |
| Documentation | ✅ | 3 files: README, Quick Start, Verification |
| Dependencies | ✅ | requirements.txt đầy đủ |
| Configuration | ✅ | .env.example với comments |
| Scripts | ✅ | start_with_tunnel.sh auto setup |

---

## 🎯 Kết luận

✅ **Project đã HOÀN THÀNH đầy đủ yêu cầu**:

1. ✅ Sử dụng **FastAPI** làm backend
2. ✅ Sử dụng **Ngrok** để public API ra internet
3. ✅ Tích hợp **Hugging Face** model (SmolLM2-1.7B-Instruct)
4. ✅ Backend phục vụ API qua **Function Calling**
5. ✅ Tích hợp vào **website Tourism** hiện có
6. ✅ Docs đầy đủ cho người khác **cài đặt và sử dụng**

**Người khác có thể**:
- Clone project
- Cài dependencies trong 5 phút
- Chạy `./start_with_tunnel.sh`
- Có ngay public API với Hugging Face AI
- Truy cập từ mọi nơi qua ngrok URL

---

**MSSV**: 24125005  
**Course**: Computational Thinking Lab 09  
**Project**: Tourism Website with AI Chatbot  
**Status**: ✅ Production Ready
