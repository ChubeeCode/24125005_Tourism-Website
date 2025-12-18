# 🚀 Quick Start Guide - Tourism Website (MSSV: 24125005)

## 📦 Cài đặt nhanh (5 phút)

### 1. Setup Environment
```bash
# Di chuyển đến thư mục cha
cd /path/to/Lab09

# Tạo virtual environment
python3 -m venv .venv

# Kích hoạt (Linux/Mac fish):
source .venv/bin/activate.fish
# Hoặc bash/zsh:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate

# Cài đặt dependencies
cd 24125005_Lab09
pip install -r requirements.txt
```

### 2. Cấu hình API Keys
```bash
# Copy template
cp .env.example .env

# Chỉnh sửa .env với API keys của bạn:
# - OPENWEATHER_API_KEY (bắt buộc)
# - NGROK_AUTHTOKEN (nếu muốn public API)
# - HUGGING_FACE_API_KEY (optional)

# Download firebase-credentials.json từ Firebase Console
# Đặt vào thư mục 24125005_Lab09/
```

### 3. Chạy Application

**Option A: Local Only (2 terminals)**
```bash
# Terminal 1 - FastAPI Backend
cd 24125005_Lab09
source ../.venv/bin/activate.fish
python fastapi_app.py
# Chờ model load (1-3 phút lần đầu)
# ✅ Model loaded: HuggingFaceTB/SmolLM2-1.7B-Instruct

# Terminal 2 - Flask Web Server
cd 24125005_Lab09
source ../.venv/bin/activate.fish
python app.py

# Truy cập: http://localhost:5000
```

**Option B: Public API với Ngrok (KHUYẾN NGHỊ)**
```bash
# Bước 1: Cài ngrok và config authtoken
ngrok config add-authtoken YOUR_NGROK_TOKEN

# Bước 2: Terminal 1 - Run script tự động
cd 24125005_Lab09
./start_with_tunnel.sh
# ✅ Public URL: https://xxx.ngrok-free.dev

# Bước 3: Terminal 2 - Flask
cd 24125005_Lab09
source ../.venv/bin/activate.fish
python app.py

# Truy cập local: http://localhost:5000
# API public: https://xxx.ngrok-free.dev/docs
```

---

## 🎯 Test nhanh

### Test AI Chatbox
1. Mở http://localhost:5000
2. Click icon chat (💬) góc dưới phải
3. Gõ: "Tìm 5 quán cafe ở Paris"
4. Xem POIs hiển thị trên map

### Test Public API
```bash
curl -X POST "https://YOUR_NGROK_URL/api/ai/parse-query" \
  -H "Content-Type: application/json" \
  -d '{"query": "Find 10 museums in Tokyo"}'
```

---

## 📚 Tài liệu đầy đủ

- **README.md**: Hướng dẫn chi tiết cài đặt và sử dụng
- **VERIFICATION.md**: Checklist xác nhận tính năng
- **QUICK_START_GUIDE.md**: Hướng dẫn này

---

## ⚠️ Troubleshooting

### Lỗi: Module not found
```bash
pip install -r requirements.txt
```

### Lỗi: Firebase credentials
```bash
# Download firebase-credentials.json từ Firebase Console
# Settings > Service Accounts > Generate New Private Key
```

### Lỗi: Ngrok connection failed
```bash
# Check internet connection
# Verify authtoken:
ngrok config add-authtoken YOUR_TOKEN
# Hoặc disable ngrok trong .env:
USE_NGROK=false
```

### Model tải chậm
- Lần đầu model tải ~3.4GB, mất 1-3 phút
- Các lần sau nhanh hơn (model đã cache)

---

## 🎓 Tech Stack

- **Backend**: Flask 3.0.0 + FastAPI 0.109.0
- **AI Model**: Hugging Face SmolLM2-1.7B-Instruct
- **Tunnel**: Ngrok (pyngrok 7.2.2)
- **Database**: Firebase Authentication
- **Map**: Leaflet.js + OpenStreetMap
- **APIs**: OpenWeather, Nominatim, Overpass

---

## 👨‍🎓 Student Info

- **MSSV**: 24125005
- **Project**: Tourism Website with AI Chatbot
- **Course**: Computational Thinking Lab 09
