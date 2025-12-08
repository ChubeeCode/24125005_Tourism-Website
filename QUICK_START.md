# Hướng dẫn nhanh - Quick Start Guide

## 🚀 Bắt đầu nhanh trong 5 phút

### Bước 1: Cài đặt thư viện
```bash
pip install -r requirements.txt
```

### Bước 2: Cấu hình Firebase (Bắt buộc cho tính năng đăng nhập)

#### A. Tạo Firebase Project
1. Truy cập: https://console.firebase.google.com/
2. Click "Add project" → Nhập tên → Tạo project

#### B. Cấu hình Web App
1. Click icon **</>** (Web)
2. Đăng ký app → Copy **firebaseConfig**
3. Mở `templates/index.html` (dòng ~710)
4. Thay thế config:
```javascript
const firebaseConfig = {
    apiKey: "Paste-your-apiKey-here",
    authDomain: "your-project.firebaseapp.com",
    projectId: "your-project-id",
    storageBucket: "your-project.appspot.com",
    messagingSenderId: "123456789",
    appId: "your-app-id"
};
```

#### C. Bật Google Sign-in
1. Vào **Authentication** → **Sign-in method**
2. Click **Google** → Enable → Save

#### D. Tải Service Account Key
1. **Settings** ⚙️ → **Service accounts**
2. Click "Generate new private key"
3. Đổi tên file thành: `firebase-credentials.json`
4. Đặt file trong thư mục gốc (cùng cấp `app.py`)

### Bước 3: Chạy ứng dụng
```bash
python app.py
```

Truy cập: **http://localhost:5000**

---

## 📁 Cấu trúc thư mục sau khi setup

```
24125005_Lab07/
├── app.py
├── requirements.txt
├── firebase-credentials.json  ← Cần thêm file này
├── FIREBASE_SETUP.md          ← Hướng dẫn chi tiết
├── QUICK_START.md             ← File này
├── README.md
└── templates/
    └── index.html            ← Cần update Firebase config
```

---

## ✅ Kiểm tra

- [ ] Đã cài đặt `pip install -r requirements.txt`
- [ ] Đã tạo Firebase project
- [ ] Đã update Firebase config trong `index.html`
- [ ] Đã bật Google Authentication
- [ ] Đã có file `firebase-credentials.json` trong thư mục gốc
- [ ] Chạy `python app.py` thành công
- [ ] Đăng nhập với Google hoạt động

---

## ⚠️ Lưu ý

- **KHÔNG** commit file `firebase-credentials.json` lên Git (đã có trong `.gitignore`)
- File này chứa thông tin bảo mật, giữ kín!
- Nếu không cần đăng nhập, app vẫn chạy được các tính năng khác

---

## 🆘 Gặp lỗi?

### "Firebase initialization failed"
→ Kiểm tra file `firebase-credentials.json` đã có trong thư mục gốc chưa

### "Firebase: Error (auth/...)"
→ Kiểm tra Firebase config trong `index.html` và đảm bảo Google Sign-in đã được bật

### Import errors khi chạy
→ Chạy lại: `pip install -r requirements.txt`

---

## 📖 Tài liệu chi tiết

Xem file **FIREBASE_SETUP.md** để có hướng dẫn chi tiết hơn với ảnh minh họa.
