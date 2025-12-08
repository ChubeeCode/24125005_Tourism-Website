# Travel Website - Du lịch thông minh

Website du lịch với các tính năng:
- 🔐 **Đăng nhập/Đăng ký với Google** (Firebase Authentication)
- 🗺️ Tìm kiếm địa điểm và hiển thị 5 POIs (Points of Interest) gần đó
- 📍 Hiển thị markers trên bản đồ với thông tin chi tiết và khoảng cách
- 🌤️ Thông tin thời tiết thời gian thực
- 🔤 Dịch văn bản từ tiếng Anh sang tiếng Việt

## Công nghệ sử dụng

- **Backend**: Flask (Python)
- **Frontend**: HTML, CSS, JavaScript, Leaflet.js
- **Authentication**: Firebase Authentication (Google Sign-in)
- **APIs**:
  - Firebase Admin SDK (Xác thực người dùng)
  - OpenStreetMap Nominatim (Geocoding)
  - Overpass API (POIs)
  - OpenWeather API (Thời tiết)
  - Google Translate (Dịch thuật - googletrans)

## Cài đặt

### 1. Cài đặt Dependencies

Tạo môi trường ảo (nếu chưa có):
```bash
python -m venv .venv
```

Kích hoạt môi trường ảo:
```bash
# Linux/Mac
source .venv/bin/activate.fish  # for fish shell
# hoặc
source .venv/bin/activate  # for bash/zsh

# Windows
.venv\Scripts\activate
```

Cài đặt các thư viện cần thiết:
```bash
pip install -r requirements.txt
```

### 2. Cấu hình Firebase Authentication

⚠️ **QUAN TRỌNG**: Để tính năng đăng nhập hoạt động, bạn cần cấu hình Firebase.

Xem hướng dẫn chi tiết trong file: **[FIREBASE_SETUP.md](FIREBASE_SETUP.md)**

Tóm tắt các bước:
1. Tạo Firebase project tại https://console.firebase.google.com/
2. Thêm Web App và copy Firebase config
3. Bật Google Authentication
4. Tải Firebase Admin SDK credentials (file JSON)
5. Đổi tên file thành `firebase-credentials.json` và đặt trong thư mục gốc
6. Cập nhật Firebase config trong `templates/index.html`

## Chạy ứng dụng

```bash
python app.py
```

Mở trình duyệt và truy cập: http://localhost:5000

## Hướng dẫn sử dụng

1. **Đăng nhập**: Click nút "🔓 Đăng nhập" ở góc trên bên phải và chọn "Đăng nhập với Google"
2. **Tìm kiếm địa điểm**: Nhập tên địa điểm (ví dụ: Paris, Tokyo, Hanoi) và nhấn "Tìm kiếm"
3. **Xem POIs**: Website sẽ hiển thị 5 địa điểm du lịch gần đó với thông tin khoảng cách
4. **Xem thời tiết**: Thông tin thời tiết sẽ tự động hiển thị cho địa điểm đã tìm
5. **Dịch văn bản**: Nhập văn bản tiếng Anh vào ô dịch và nhấn "Dịch sang Tiếng Việt"
6. **Quản lý tài khoản**: Click vào avatar để xem thông tin và đăng xuất

## API Key

OpenWeather API Key đã được cấu hình sẵn trong code: `e8765edc6c716f44e10c740368c59893`

## Tính năng

- ✅ Tìm kiếm địa điểm bằng tên
- ✅ Hiển thị 5 POIs gần nhất (bảo tàng, di tích, điểm tham quan, v.v.)
- ✅ Tính khoảng cách từ địa điểm chính đến từng POI
- ✅ Hiển thị markers trên bản đồ tương tác
- ✅ Thông tin thời tiết chi tiết (nhiệt độ, độ ẩm, tốc độ gió)
- ✅ Dịch văn bản Anh - Việt
- ✅ Giao diện đẹp, responsive

## Lưu ý

- OpenStreetMap và Overpass API là miễn phí và không yêu cầu API key
- Vui lòng sử dụng có trách nhiệm và không spam các API
