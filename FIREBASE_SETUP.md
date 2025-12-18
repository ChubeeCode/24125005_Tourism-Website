# Hướng dẫn cấu hình Firebase Authentication

## Bước 1: Tạo Firebase Project

1. Truy cập [Firebase Console](https://console.firebase.google.com/)
2. Click "Add project" (Thêm dự án)
3. Nhập tên project (ví dụ: "Travel-Website")
4. Click "Continue" và làm theo hướng dẫn
5. Click "Create project"

## Bước 2: Cấu hình Web App

1. Trong Firebase Console, click vào icon **</>** (Web) để thêm Firebase vào web app
2. Đăng ký app với nickname (ví dụ: "Travel Web")
3. Copy **Firebase Configuration** (sẽ giống như sau):

```javascript
const firebaseConfig = {
  apiKey: "AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX",
  authDomain: "your-project.firebaseapp.com",
  projectId: "your-project",
  storageBucket: "your-project.appspot.com",
  messagingSenderId: "123456789012",
  appId: "1:123456789012:web:abcdefghijklmnop"
};
```

4. **QUAN TRỌNG**: Mở file `templates/index.html` và thay thế Firebase config (dòng ~710) bằng config của bạn:

```javascript
// Thay thế phần này trong index.html
const firebaseConfig = {
    apiKey: "YOUR_API_KEY_HERE",  // Thay bằng apiKey của bạn
    authDomain: "YOUR_PROJECT_ID.firebaseapp.com",  // Thay bằng authDomain của bạn
    projectId: "YOUR_PROJECT_ID",  // Thay bằng projectId của bạn
    storageBucket: "YOUR_PROJECT_ID.appspot.com",
    messagingSenderId: "YOUR_MESSAGING_SENDER_ID",
    appId: "YOUR_APP_ID"
};
```

## Bước 3: Bật Google Authentication

1. Trong Firebase Console, vào **Build** → **Authentication**
2. Click "Get started"
3. Chọn tab **Sign-in method**
4. Click vào **Google**
5. Toggle "Enable" → ON
6. Chọn email hỗ trợ dự án
7. Click "Save"

## Bước 4: Tải Firebase Admin SDK Credentials

1. Trong Firebase Console, click vào icon ⚙️ (Settings) → **Project settings**
2. Chọn tab **Service accounts**
3. Click "Generate new private key"
4. Một file JSON sẽ được tải về
5. **Đổi tên file thành `firebase-credentials.json`**
6. **Di chuyển file vào thư mục gốc của project** (cùng cấp với `app.py`)

⚠️ **BẢO MẬT**: File `firebase-credentials.json` chứa thông tin nhạy cảm. Đừng commit lên Git!

## Bước 5: Cài đặt Dependencies

Chạy lệnh sau để cài đặt các thư viện cần thiết:

```bash
pip install -r requirements.txt
```

## Bước 6: Chạy ứng dụng

```bash
python app.py
```

Truy cập: http://localhost:5000

## Cấu trúc thư mục sau khi hoàn thành

```
24125005_Lab07/
├── app.py
├── requirements.txt
├── firebase-credentials.json  ← File này cần thêm
├── FIREBASE_SETUP.md
├── README.md
└── templates/
    └── index.html
```

## Kiểm tra hoạt động

1. Mở website tại http://localhost:5000
2. Click nút "🔓 Đăng nhập" ở góc trên bên phải
3. Click "Đăng nhập với Google"
4. Chọn tài khoản Google
5. Sau khi đăng nhập thành công, avatar của bạn sẽ hiển thị

## Xử lý lỗi thường gặp

### Lỗi: "Firebase initialization failed"
- Kiểm tra xem file `firebase-credentials.json` đã có trong thư mục gốc chưa
- Đảm bảo tên file chính xác

### Lỗi: "Firebase: Error (auth/...)"
- Kiểm tra Firebase config trong `index.html` đã đúng chưa
- Đảm bảo Google Sign-in đã được bật trong Firebase Console

### Lỗi: "Invalid token"
- Kiểm tra kết nối internet
- Thử đăng xuất và đăng nhập lại

## Tính năng đã thêm

✅ Đăng nhập/Đăng ký bằng Google  
✅ Hiển thị thông tin user (avatar, email, tên)  
✅ Xác thực token với backend  
✅ Quản lý session  
✅ Đăng xuất  

## Bảo mật

- Token được xác thực ở cả frontend (Firebase) và backend (Flask)
- Session được quản lý an toàn
- Firebase Admin SDK kiểm tra tính hợp lệ của token
- Credentials được bảo vệ (không commit vào Git)

## Hỗ trợ

Nếu gặp vấn đề, tham khảo:
- [Firebase Authentication Docs](https://firebase.google.com/docs/auth)
- [Firebase Admin Python SDK](https://firebase.google.com/docs/admin/setup)
