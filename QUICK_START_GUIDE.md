# 🚀 Quick Start Guide - Tourism Website

Hướng dẫn nhanh để cài đặt và chạy website du lịch trong 10 phút.

---

## 📦 Bước 1: Cài đặt Dependencies

### 1.1. Clone Repository
```bash
git clone https://github.com/ChubeeCode/24125005_Tourism-Website.git
cd 24125005_Tourism-Website
```

### 1.2. Tạo Virtual Environment
```bash
# Tạo virtual environment
python3 -m venv .venv

# Kích hoạt virtual environment
# Linux/Mac (fish shell):
source .venv/bin/activate.fish

# Linux/Mac (bash/zsh):
source .venv/bin/activate

# Windows:
.venv\Scripts\activate
```

### 1.3. Cài đặt các thư viện
```bash
pip install -r requirements.txt
```

⏱️ **Lưu ý:** Quá trình này mất 5-10 phút, tải ~2GB PyTorch và dependencies.

---

## 🔑 Bước 2: Cấu hình API Keys

### 2.1. Tạo file .env
```bash
# Copy template
cp .env.example .env
```

### 2.2. Lấy Firebase Credentials

**Bước 2.2.1:** Truy cập Firebase Console  
🔗 https://console.firebase.google.com/

**Bước 2.2.2:** Chọn/Tạo project của bạn

**Bước 2.2.3:** Lấy Service Account Key
1. Vào **Project Settings** (⚙️) > **Service Accounts**
2. Click **"Generate New Private Key"**
3. Xác nhận và tải file JSON về
4. **Đổi tên** file thành `firebase-credentials.json`
5. **Di chuyển** file vào thư mục project

**Bước 2.2.4:** Bật Google Authentication
1. Vào **Authentication** > **Sign-in method**
2. Click **Google** và bật **Enable**
3. Thêm email support (bất kỳ)
4. Click **Save**

**Bước 2.2.5:** Thêm Authorized Domain
1. Trong **Authentication** > **Settings**
2. Scroll xuống **Authorized domains**
3. Đảm bảo `localhost` có trong danh sách
4. Nếu không có, click **Add domain** và thêm `localhost`

### 2.3. Lấy Firebase Config (cho .env)

1. Vào **Project Settings** > **General**
2. Scroll xuống phần **Your apps**
3. Click vào Web app hoặc **Add app** nếu chưa có
4. Copy các giá trị và điền vào file `.env`:

```env
FIREBASE_API_KEY="YOUR_API_KEY"
FIREBASE_AUTH_DOMAIN="your-project.firebaseapp.com"
FIREBASE_PROJECT_ID="your-project-id"
FIREBASE_STORAGE_BUCKET="your-project.firebasestorage.app"
FIREBASE_MESSAGING_SENDER_ID="123456789"
FIREBASE_APP_ID="1:123456789:web:abcdef123456"
FIREBASE_MEASUREMENT_ID="G-XXXXXXXXXX"
```

### 2.4. Lấy OpenWeather API Key (Optional)

1. Đăng ký miễn phí tại: https://openweathermap.org/api
2. Tạo API key (Free tier - 1000 calls/day)
3. Thêm vào `.env`:
```env
OPENWEATHER_API_KEY="your_openweather_api_key_here"
```

⚠️ **Không có OpenWeather key:** Tính năng thời tiết sẽ không hoạt động, nhưng website vẫn chạy bình thường.

---

## 🚀 Bước 3: Chạy Website

### 3.1. Mở 2 Terminal

**Terminal 1 - FastAPI Backend:**
```bash
cd 24125005_Tourism-Website
source .venv/bin/activate.fish  # hoặc activate phù hợp với shell của bạn
python3 fastapi_app.py
```

Đợi cho đến khi thấy:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
⚠️ Warning: Could not load model. Falling back to regex parser.
```

**Terminal 2 - Flask Web Server:**
```bash
cd 24125005_Tourism-Website
source .venv/bin/activate.fish  # hoặc activate phù hợp với shell của bạn
python3 app.py
```

Đợi cho đến khi thấy:
```
* Running on http://127.0.0.1:5000
```

### 3.2. Truy cập Website

Mở trình duyệt và vào: **http://localhost:5000**

---

## ✅ Kiểm tra Website hoạt động

1. **Bản đồ hiển thị:** ✓ Nên thấy bản đồ thế giới
2. **Tìm kiếm địa điểm:** Nhập "Paris" và chọn POI type, click "Tìm kiếm"
3. **AI Chatbot:** Click icon 💬, gõ "5 cafe Paris"
4. **Đăng nhập Google:** Click nút "Đăng nhập bằng Google"

---

## 🐛 Troubleshooting

### Lỗi: "Token used too early" khi đăng nhập Google

**Nguyên nhân:** Đồng hồ hệ thống không đồng bộ

**Giải pháp:**
1. Vào **System Settings** > **Date & Time**
2. Bật **Automatic Date & Time** và **Automatic Time Zone**
3. Hoặc chạy lệnh: `sudo timedatectl set-ntp true`
4. **Xóa cookies** của localhost:5000 trong trình duyệt
5. **Reload trang** (Ctrl+Shift+R) và đăng nhập lại

### Lỗi: Module not found

```bash
# Đảm bảo virtual environment được kích hoạt
source .venv/bin/activate.fish

# Cài lại dependencies
pip install -r requirements.txt
```

### Lỗi: Port đã được sử dụng

```bash
# Kill process trên port 8000
lsof -ti:8000 | xargs kill -9

# Kill process trên port 5000
lsof -ti:5000 | xargs kill -9
```

### Firebase authentication không hoạt động

1. Kiểm tra file `firebase-credentials.json` có trong thư mục project
2. Kiểm tra Google Sign-in đã bật trong Firebase Console
3. Kiểm tra `localhost` có trong Authorized domains
4. Xóa cache/cookies và thử lại

---

## 📚 Tài liệu chi tiết

Xem file `README.md` để biết thêm thông tin về:
- Architecture và cấu trúc project
- API endpoints
- Tính năng chi tiết
- Development guide

---

## 🎓 Thông tin

**Student ID:** 24125005  
**Course:** Computational Thinking  
**Project:** Tourism Website with AI Chatbot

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
