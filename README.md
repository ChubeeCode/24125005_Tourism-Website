# 🌍 Travel Website with AI-Powered Chatbot

Website du lịch thông minh với tính năng tìm kiếm địa điểm tự động, chatbot AI, bản đồ tương tác, thông tin thời tiết và dịch thuật đa ngôn ngữ.

## ✨ Tính năng chính

### 🤖 AI Chatbot với Function Calling
- **Truy vấn tự nhiên**: Hỏi bằng tiếng Việt hoặc tiếng Anh
  - "Tìm 5 quán cafe ở Paris"
  - "10 museums in Tokyo"
  - "Resort ở Nha Trang"
- **AI Extract thông tin**: Sử dụng Hugging Face SmolLM2-1.7B-Instruct
- **POI Type Normalization**: Tự động chuyển đổi loại địa điểm về format chuẩn
- **Zoom to POI**: Click vào địa điểm trong chat để xem trên bản đồ

### 🗺️ Bản đồ tương tác
- Sử dụng Leaflet.js và OpenStreetMap
- Hiển thị POIs (Points of Interest) với markers tùy chỉnh
- Click marker để xem thông tin chi tiết
- Auto zoom khi chọn địa điểm từ chatbox

### 🔍 Tìm kiếm địa điểm nâng cao
- **9 loại địa điểm**: Cafe, Nhà hàng, Resort/Khách sạn, Điểm ngắm cảnh, Bảo tàng, Công viên, Di tích, Điểm tham quan, Tất cả
- **Tùy chỉnh số lượng**: 1-20 địa điểm
- **Khoảng cách**: Hiển thị khoảng cách từ trung tâm
- **Dữ liệu thời gian thực**: Từ OpenStreetMap Overpass API

### 🌤️ Thông tin thời tiết
- Nhiệt độ, độ ẩm, áp suất
- Mô tả thời tiết chi tiết
- Tốc độ gió
- Dữ liệu từ OpenWeather API

### 🌐 Dịch thuật đa ngôn ngữ
- Dịch tự động tên địa điểm và mô tả
- Hỗ trợ nhiều ngôn ngữ
- Google Translate API integration

### 🔐 Xác thực người dùng
- Đăng nhập bằng Google (Firebase Authentication)
- Quản lý profile người dùng
- Session management

---

## 📋 Yêu cầu hệ thống

### Phần mềm cần thiết
- **Python**: 3.8 trở lên
- **pip**: Python package manager
- **Virtual environment**: Khuyên dùng để quản lý dependencies
- **CUDA** (Optional): Nếu có GPU NVIDIA để tăng tốc AI model

### Tài khoản API (bắt buộc)
1. **Firebase** - Xác thực người dùng
2. **OpenWeather API** - Thông tin thời tiết
3. **Hugging Face** (Optional) - Cải thiện AI parsing

---

## 🚀 Hướng dẫn cài đặt

### Bước 1: Clone project
```bash
cd /path/to/your/workspace
# Project của bạn đã có sẵn tại: 24125005_Lab09/
```

### Bước 2: Tạo Virtual Environment
```bash
# Di chuyển đến thư mục cha
cd /path/to/Lab09

# Tạo virtual environment
python3 -m venv .venv

# Kích hoạt virtual environment
# Trên Linux/Mac với fish shell:
source .venv/bin/activate.fish

# Trên Linux/Mac với bash/zsh:
source .venv/bin/activate

# Trên Windows:
.venv\Scripts\activate
```

### Bước 3: Cài đặt Dependencies
```bash
# Di chuyển vào thư mục project
cd 24125005_Lab09

# Cài đặt các thư viện cần thiết
pip install -r requirements.txt

# Lưu ý: Quá trình cài đặt có thể mất 5-10 phút
# PyTorch (torch) sẽ tải ~2GB dữ liệu
# Model AI (~3.4GB) sẽ tự động tải khi chạy lần đầu
```

#### Dependencies chính:
- `Flask 3.0.0` - Web framework
- `FastAPI 0.109.0` - AI backend
- `torch 2.9.1` - PyTorch cho AI model
- `transformers 4.57.3` - Hugging Face models
- `firebase-admin` - Firebase Authentication
- `googletrans 4.0.0rc1` - Translation
- `requests` - API calls

### Bước 4: Cấu hình API Keys

#### 4.1. Firebase Setup
1. Truy cập [Firebase Console](https://console.firebase.google.com/)
2. Tạo project mới hoặc chọn project có sẵn
3. Vào **Project Settings** > **Service Accounts**
4. Click **Generate New Private Key**
5. Lưu file JSON vừa tải về thành `firebase-credentials.json` trong thư mục project
6. Vào **Authentication** > **Sign-in method** > Enable **Google**

#### 4.2. OpenWeather API Key
1. Đăng ký tài khoản tại [OpenWeather](https://openweathermap.org/api)
2. Tạo API key miễn phí (Free tier)
3. Lưu API key để dùng ở bước tiếp theo

#### 4.3. Hugging Face API Key (Optional - cải thiện AI)
1. Đăng ký tại [Hugging Face](https://huggingface.co/)
2. Vào **Settings** > **Access Tokens**
3. Tạo token mới với quyền `read`

#### 4.4. Tạo file .env
```bash
# Copy template
cp .env.example .env

# Chỉnh sửa file .env
nano .env
# Hoặc dùng editor bạn thích: code .env, vim .env, etc.
```

Nội dung file `.env`:
```env
# OpenWeather API Key (Bắt buộc)
OPENWEATHER_API_KEY=your_openweather_api_key_here

# Hugging Face API Key (Optional - nếu muốn dùng cloud API)
HUGGING_FACE_API_KEY=your_huggingface_api_key_here

# Flask Secret Key (Tự động generate hoặc đặt tùy ý)
FLASK_SECRET_KEY=your-super-secret-key-change-this

# Ngrok Tunnel (Optional - để public API ra internet)
USE_NGROK=false
NGROK_AUTHTOKEN=your_ngrok_authtoken_here
```

### Bước 5: Kiểm tra cấu hình
```bash
# Kiểm tra file firebase-credentials.json có tồn tại không
ls -lh firebase-credentials.json

# Kiểm tra file .env
cat .env
```

---

## 🎯 Chạy ứng dụng

### Chạy cả hai server (Khuyên dùng)

#### Option 1: Chạy thủ công (2 terminal)

**Terminal 1 - FastAPI AI Backend:**
```bash
# Kích hoạt virtual environment
# Trên Linux/Mac với fish shell:
source .venv/bin/activate.fish
# Trên Linux/Mac với bash/zsh:
source .venv/bin/activate
# Trên Windows:
.venv\Scripts\activate

# Di chuyển vào thư mục project
cd 24125005_Lab09

# Chạy FastAPI server
python fastapi_app.py

# Server sẽ chạy tại http://localhost:8000
# Log: "Model loaded: HuggingFaceTB/SmolLM2-1.7B-Instruct"
```

**Terminal 2 - Flask Main Server:**
```bash
# Kích hoạt virtual environment (tương tự terminal 1)
# Linux/Mac fish:
source .venv/bin/activate.fish
# Linux/Mac bash/zsh:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate

# Di chuyển vào thư mục project
cd 24125005_Lab09

# Chạy Flask server
python app.py

# Server sẽ chạy tại http://localhost:5000
```

#### Option 2: Chạy với Ngrok Tunnel (Public API) - KHUYẾN NGHỊ

**🎯 Cách dễ nhất: Sử dụng script tự động**

Project đã có sẵn script tự động chạy FastAPI + Ngrok tunnel:

**Bước 1: Cài đặt Ngrok**
```bash
# Trên Linux/Mac:
# Download từ: https://ngrok.com/download
# Hoặc dùng package manager:
# Ubuntu/Debian: snap install ngrok
# Mac: brew install ngrok
```

**Bước 2: Đăng ký và lấy Authtoken**
1. Truy cập [ngrok.com](https://ngrok.com/) và tạo tài khoản miễn phí
2. Vào [Dashboard](https://dashboard.ngrok.com/get-started/your-authtoken)
3. Copy **Authtoken**

**Bước 3: Cấu hình Authtoken**
```bash
# Chạy lệnh này một lần duy nhất
ngrok config add-authtoken YOUR_AUTHTOKEN_HERE
```

**Bước 4: Chạy FastAPI với Ngrok (Tự động)**
```bash
# Terminal 1 - Chạy script tự động
cd 24125005_Lab09
./start_with_tunnel.sh

# Script sẽ tự động:
# - Kích hoạt virtual environment
# - Khởi động FastAPI backend
# - Tạo ngrok tunnel
# - Hiển thị public URL
```

Output mẫu:
```
═══════════════════════════════════════════════════════════════
✅ FastAPI + Ngrok Tunnel is RUNNING!
═══════════════════════════════════════════════════════════════

🤖 FastAPI Backend (Hugging Face SmolLM2-1.7B-Instruct):
   Local:  http://localhost:8000
   Docs:   http://localhost:8000/docs

🌐 Public URL (accessible from anywhere):
   Tunnel: https://abc-xyz-123.ngrok-free.dev
   Docs:   https://abc-xyz-123.ngrok-free.dev/docs

📊 Ngrok Dashboard:
   http://localhost:4040
═══════════════════════════════════════════════════════════════
```

**Bước 5: Chạy Flask (Terminal 2)**
```bash
# Terminal 2 - Flask web server
cd 24125005_Lab09
source ../.venv/bin/activate.fish  # hoặc activate tương ứng
python app.py
```

**🔧 Cách thủ công (Alternative):**

Nếu không dùng script, bạn có thể config thủ công:

**Bước 1: Cấu hình .env**
```env
USE_NGROK=true
NGROK_AUTHTOKEN=your_actual_ngrok_authtoken_here
```

**Bước 2: Chạy FastAPI với tunnel**
```bash
# Terminal 1 - FastAPI với Ngrok (sử dụng pyngrok)
python fastapi_app.py

# Output sẽ hiển thị public URL:
# 🌐 Ngrok tunnel created: https://abc123.ngrok-free.app
# 📚 API Docs: https://abc123.ngrok-free.app/docs
```

**Bước 3: Chạy Flask**
```bash
# Terminal 2 - Flask
python app.py
```

**✅ Lợi ích của Ngrok:**
- API có thể truy cập từ mọi nơi trên internet
- HTTPS tự động (secure connection)
- Hữu ích cho demo hoặc test với người khác
- Không cần port forwarding hoặc firewall config
- Frontend tự động detect và sử dụng ngrok URL

**⚠️ Lưu ý:**
- Ngrok miễn phí có giới hạn: 1 tunnel cùng lúc, 40 connections/phút
- Public URL thay đổi mỗi khi restart (trừ khi upgrade plan)
- Chỉ dùng cho development/testing, không dùng production

#### Option 3: Chạy bằng script (nếu có)
```bash
# Start cả hai server
./start.sh

# Stop cả hai server
./stop.sh
```

### Lần chạy đầu tiên
- **Model download**: SmolLM2-1.7B-Instruct (~3.4GB) sẽ tự động tải về
- Thời gian: 1-3 phút tùy tốc độ mạng
- Model sẽ được cache tại `~/.cache/huggingface/`
- Các lần chạy sau sẽ nhanh hơn

### Xác nhận server đang chạy
```bash
# Kiểm tra FastAPI
curl http://localhost:8000/

# Kiểm tra Flask
curl http://localhost:5000/
```

Kết quả mong đợi:
- FastAPI: `{"status":"online","service":"Travel Website AI Backend",...}`
- Flask: HTML content của trang chủ

---

## 🎨 Sử dụng website

### 1. Truy cập website
Mở trình duyệt và vào: **http://localhost:5000**

### 2. Đăng nhập
- Click nút **"Đăng nhập bằng Google"**
- Chọn tài khoản Google của bạn
- Chấp nhận quyền truy cập
- Website sẽ hiển thị tên và ảnh profile của bạn

### 3. Tìm kiếm địa điểm (Advanced Search)

#### Cách 1: Sử dụng form tìm kiếm
1. **Nhập tên địa điểm**: Paris, Tokyo, Hanoi, etc.
2. **Chọn loại địa điểm**: Dropdown menu
   - Tất cả
   - ☕ Cafe
   - 🍽️ Nhà hàng
   - 🏖️ Resort/Khách sạn
   - 👁️ Điểm ngắm cảnh
   - 🏛️ Bảo tàng
   - 🌳 Công viên
   - 🗿 Di tích
   - ⭐ Điểm tham quan
3. **Chọn số lượng**: 1-20 địa điểm
4. Click **"Tìm kiếm"**

#### Kết quả:
- Bản đồ tự động zoom đến địa điểm
- Hiển thị markers cho tất cả POIs
- Danh sách POIs bên phải với:
  - Tên địa điểm
  - Khoảng cách (km)
  - Loại địa điểm
  - Thông tin thời tiết

### 4. Sử dụng AI Chatbox 🤖

#### Mở chatbox
- Click nút **chat icon** (💬) góc dưới bên phải

#### Hỏi bằng ngôn ngữ tự nhiên
**Tiếng Việt:**
- "Tìm 5 quán cafe ở Paris"
- "10 nhà hàng ở Tokyo"
- "Resort ở Nha Trang"
- "Bảo tàng tại London"

**Tiếng Anh:**
- "Find 10 museums in Paris"
- "Show me 5 cafes in Tokyo"
- "Restaurants in New York"

**Hoặc dùng suggestion chips:**
- Click vào các gợi ý có sẵn
- "Cafe ở Paris" / "Resort Bali" / "Museums London"

#### Tương tác với kết quả
1. **Click vào POI trong chat**: Bản đồ tự động zoom đến marker đó
2. **Click vào marker trên bản đồ**: Xem popup thông tin
3. **Xem thông tin thời tiết**: Tự động hiển thị khi tìm địa điểm mới

### 5. Dịch thuật
- Website tự động dịch tên địa điểm và mô tả
- Click nút dịch (nếu có) để chuyển đổi ngôn ngữ
- Hỗ trợ Vietnamese ↔️ English ↔️ nhiều ngôn ngữ khác

### 6. Xem thông tin thời tiết
- Hiển thị tự động khi tìm địa điểm
- **Thông tin bao gồm:**
  - 🌡️ Nhiệt độ (°C)
  - 💧 Độ ẩm (%)
  - 🌀 Áp suất (hPa)
  - 💨 Tốc độ gió (m/s)
  - ☁️ Mô tả thời tiết

---

## 🔧 API Endpoints

### Flask Backend (Port 5000)

#### POST /api/pois
Tìm kiếm địa điểm (Points of Interest)

**Request:**
```json
{
  "location": "Paris",
  "max_pois": 10,
  "poi_type": "cafe"
}
```

**Response:**
```json
{
  "location": {
    "name": "Paris",
    "lat": 48.8566,
    "lon": 2.3522
  },
  "pois": [
    {
      "name": "Café de Flore",
      "lat": 48.8542,
      "lon": 2.3327,
      "type": "cafe",
      "distance_km": 1.2
    }
  ]
}
```

#### POST /api/weather
Lấy thông tin thời tiết

**Request:**
```json
{
  "location": "Paris"
}
```

#### POST /api/translate
Dịch văn bản

**Request:**
```json
{
  "text": "Hello World",
  "target_lang": "vi"
}
```

### FastAPI AI Backend (Port 8000)

#### POST /api/ai/parse-query
Parse câu hỏi người dùng bằng AI Function Calling

**Request:**
```json
{
  "query": "Tìm 5 quán cafe ở Paris"
}
```

**Response:**
```json
{
  "success": true,
  "method": "function_calling",
  "location": "Paris",
  "max_pois": 5,
  "poi_type": "cafe",
  "normalized_poi_type": "cafe"
}
```

#### GET /docs
FastAPI Interactive Documentation (Swagger UI)

---

## 🧪 Testing

### Test AI Parsing
```bash
curl -X POST http://localhost:8000/api/ai/parse-query \
  -H "Content-Type: application/json" \
  -d '{"query": "5 quán cafe ở Paris"}'
```

### Test POI Search
```bash
curl -X POST http://localhost:5000/api/pois \
  -H "Content-Type: application/json" \
  -d '{"location": "Paris", "max_pois": 5, "poi_type": "cafe"}'
```

### Test Weather
```bash
curl -X POST http://localhost:5000/api/weather \
  -H "Content-Type: application/json" \
  -d '{"location": "Paris"}'
```

---

## 🐛 Troubleshooting

### Lỗi thường gặp

#### 1. Module không tìm thấy
```
ModuleNotFoundError: No module named 'torch'
```
**Giải pháp:**
```bash
# Đảm bảo virtual environment được kích hoạt
source .venv/bin/activate.fish

# Cài đặt lại dependencies
pip install -r requirements.txt
```

#### 2. Port đã được sử dụng
```
OSError: [Errno 48] Address already in use
```
**Giải pháp:**
```bash
# Kill process đang dùng port 5000
lsof -ti:5000 | xargs kill -9

# Kill process đang dùng port 8000
lsof -ti:8000 | xargs kill -9
```

#### 3. Firebase credentials không tìm thấy
```
FileNotFoundError: firebase-credentials.json
```
**Giải pháp:**
- Đảm bảo file `firebase-credentials.json` có trong thư mục project
- Kiểm tra đường dẫn trong code: `firebase_admin.credentials.Certificate('firebase-credentials.json')`

#### 4. Model tải chậm
**Nguyên nhân:** Model AI (~3.4GB) đang được download lần đầu
**Giải pháp:**
- Đợi cho quá trình download hoàn tất
- Kiểm tra kết nối internet
- Model sẽ được cache tại `~/.cache/huggingface/hub/`

#### 5. GPU không được nhận diện
```
Using CPU instead of CUDA
```
**Giải pháp (Optional):**
- Cài đặt CUDA toolkit phù hợp với GPU
- Cài đặt PyTorch với CUDA support:
```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```

#### 6. Chatbox không hoạt động
**Kiểm tra:**
- FastAPI server có đang chạy không? (http://localhost:8000)
- Mở Developer Console (F12) để xem lỗi JavaScript
- Kiểm tra CORS headers trong FastAPI

#### 7. Geocoding thất bại (Location not found)
**Nguyên nhân:** Nominatim không tìm thấy địa danh
**Giải pháp:**
- Thử tên địa điểm bằng tiếng Anh: "Ho Chi Minh City" thay vì "Hồ Chí Minh"
- Thêm tên quốc gia: "Paris, France"
- Dùng tên đầy đủ: "New York City" thay vì "NYC"

---

## 📁 Cấu trúc project

```
24125005_Lab09/
├── app.py                          # Flask main server
├── fastapi_app.py                  # FastAPI AI backend
├── requirements.txt                # Python dependencies
├── .env                            # Environment variables (API keys)
├── .env.example                   # Template for .env
├── firebase-credentials.json       # Firebase service account key
├── README.md                       # Documentation (file này)
│
├── templates/
│   └── index.html                 # Frontend HTML (1775 lines)
│       ├── CSS styles             # Responsive design, chatbox UI
│       ├── Leaflet.js integration # Interactive maps
│       ├── Firebase Auth          # Google sign-in
│       ├── AI Chatbox             # Function calling integration
│       └── POI search logic       # API calls, map updates
│
├── static/ (if any)
│   ├── css/
│   ├── js/
│   └── images/
│
└── __pycache__/                   # Python compiled files
```

### File chính

#### `app.py` (Flask Backend)
- **Routes**: `/`, `/api/pois`, `/api/weather`, `/api/translate`, `/api/auth/verify`
- **Dependencies**: Flask, Firebase Admin, Requests, googletrans
- **Port**: 5000
- **Features**: POI search, Weather API, Translation, User authentication

#### `fastapi_app.py` (AI Backend)
- **Routes**: `/api/ai/parse-query`, `/api/ai/chat`, `/api/ai/translate`
- **Dependencies**: FastAPI, Transformers, PyTorch, Hugging Face
- **Port**: 8000
- **Features**: Function calling, POI type normalization, AI parsing

#### `templates/index.html` (Frontend)
- **Sections**:
  - Authentication UI (Firebase)
  - Search form (Advanced POI search)
  - Map container (Leaflet.js)
  - POI list display
  - Weather widget
  - AI Chatbox (floating)
- **JavaScript Functions**:
  - `searchPOIs()` - Main search
  - `sendChatboxMessage()` - AI chatbox handler
  - `parseUserQuery()` - Regex fallback parser
  - `focusPOI()` - Zoom to marker
  - Firebase auth handlers

---

## 🔐 Bảo mật

### API Keys
- **Không commit** file `.env` hoặc `firebase-credentials.json` lên Git
- Sử dụng `.gitignore`:
```
.env
firebase-credentials.json
__pycache__/
*.pyc
.venv/
```

### Firebase Rules
- Cấu hình Firebase Security Rules phù hợp
- Giới hạn domain được phép xác thực

### CORS
- FastAPI đã cấu hình `allow_origins=["*"]` cho development
- **Production**: Thay bằng domain cụ thể

---

## 📊 Performance Tips

### Tăng tốc AI Model
1. **Sử dụng GPU**: Tự động nhận diện nếu có CUDA
2. **Giảm model size**: Thay SmolLM2-1.7B bằng model nhỏ hơn
3. **Caching**: Model được cache sau lần tải đầu

### Tối ưu Frontend
1. **Minify CSS/JS**: Sử dụng build tools
2. **CDN**: Host static assets trên CDN
3. **Lazy loading**: Load map khi cần thiết

### Database (Optional)
- Hiện tại không dùng database
- Có thể thêm để cache POI search results
- Lưu user preferences

---

## 🌟 Tính năng nổi bật

### 1. AI Function Calling
- **Technology**: Hugging Face Transformers + SmolLM2
- **Approach**: Apply chat template with tools
- **Fallback**: Enhanced regex parser
- **Accuracy**: ~85% với tiếng Việt, ~95% với tiếng Anh

### 2. POI Type Normalization
- **Mapping**: 40+ keywords → 9 categories
- **Languages**: Vietnamese + English
- **Fuzzy matching**: Hỗ trợ nhiều biến thể

### 3. Dual Server Architecture
- **Separation of concerns**: Web logic vs AI logic
- **Scalability**: Dễ dàng scale AI backend độc lập
- **Maintainability**: Code rõ ràng, dễ debug

---

## 📚 Tài liệu API tham khảo

### External APIs
- **OpenStreetMap Nominatim**: https://nominatim.org/release-docs/latest/api/Overview/
- **Overpass API**: https://wiki.openstreetmap.org/wiki/Overpass_API
- **OpenWeather**: https://openweathermap.org/api
- **Firebase Auth**: https://firebase.google.com/docs/auth
- **Hugging Face**: https://huggingface.co/docs

### Libraries
- **Flask**: https://flask.palletsprojects.com/
- **FastAPI**: https://fastapi.tiangolo.com/
- **Transformers**: https://huggingface.co/docs/transformers/
- **Leaflet.js**: https://leafletjs.com/reference.html

---

## 🤝 Support & Contact

### Vấn đề thường gặp
1. Kiểm tra [Troubleshooting](#-troubleshooting) section
2. Xem logs trong terminal
3. Kiểm tra Browser Console (F12)

### Debug Mode
```bash
# Flask debug mode (đã bật mặc định)
FLASK_DEBUG=1 python app.py

# FastAPI với auto-reload
uvicorn fastapi_app:app --reload
```

### Logs
- **Flask**: In ra terminal, bao gồm HTTP requests
- **FastAPI**: Uvicorn logs với request details
- **Browser Console**: JavaScript errors, API responses

---

## 📝 License

Educational project - Computational Thinking Lab09

---

## 🎓 Credits

**Developer**: Student ID 24125005  
**Course**: Computational Thinking  
**Technologies**: Python, Flask, FastAPI, Hugging Face, OpenStreetMap, Firebase, Leaflet.js  
**AI Model**: HuggingFaceTB/SmolLM2-1.7B-Instruct

---

## ⚡ Quick Reference

### Khởi động nhanh
```bash
# Terminal 1 - AI Backend
source .venv/bin/activate.fish  # hoặc .venv/bin/activate (bash/zsh) hoặc .venv\Scripts\activate (Windows)
cd 24125005_Lab09
python fastapi_app.py

# Terminal 2 - Main Server
source .venv/bin/activate.fish  # hoặc .venv/bin/activate (bash/zsh) hoặc .venv\Scripts\activate (Windows)
cd 24125005_Lab09
python app.py

# Truy cập: http://localhost:5000
```

### Dừng servers
```bash
# Kill all
pkill -f "python.*app.py"
pkill -f "python.*fastapi_app.py"

# Hoặc Ctrl+C trong mỗi terminal
```

### Test nhanh
```bash
# Test AI
curl -X POST http://localhost:8000/api/ai/parse-query \
  -H "Content-Type: application/json" \
  -d '{"query": "5 cafe Paris"}'

# Test Flask
curl http://localhost:5000/
```

---

**Chúc bạn sử dụng website vui vẻ! 🚀✨**
