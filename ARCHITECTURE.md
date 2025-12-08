# Architecture Overview - Kiến trúc hệ thống

## 🏗️ Sơ đồ kiến trúc

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER BROWSER                             │
│                                                                  │
│  ┌────────────────────────────────────────────────────────┐    │
│  │              Frontend (index.html)                     │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌─────────────┐  │    │
│  │  │  Auth UI     │  │   Map UI     │  │  Weather    │  │    │
│  │  │  - Modal     │  │  - Leaflet   │  │  - Info     │  │    │
│  │  │  - Avatar    │  │  - Markers   │  │  - Display  │  │    │
│  │  │  - Menu      │  │  - POIs      │  │             │  │    │
│  │  └──────────────┘  └──────────────┘  └─────────────┘  │    │
│  │                                                         │    │
│  │  ┌────────────────────────────────────────────────┐   │    │
│  │  │      Firebase JavaScript SDK                   │   │    │
│  │  │  - firebase.auth()                             │   │    │
│  │  │  - GoogleAuthProvider                          │   │    │
│  │  │  - signInWithPopup()                           │   │    │
│  │  └────────────────────────────────────────────────┘   │    │
│  └────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ HTTPS
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    FIREBASE SERVICES                             │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │            Firebase Authentication                        │  │
│  │  - Google OAuth 2.0                                      │  │
│  │  - Token Generation                                      │  │
│  │  - User Management                                       │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ ID Token
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    FLASK BACKEND (app.py)                        │
│                                                                  │
│  ┌────────────────────────────────────────────────────────┐    │
│  │          Firebase Admin SDK                            │    │
│  │  - Token Verification                                  │    │
│  │  - User Info Retrieval                                 │    │
│  └────────────────────────────────────────────────────────┘    │
│                                                                  │
│  ┌────────────────────────────────────────────────────────┐    │
│  │                    API Endpoints                       │    │
│  │                                                         │    │
│  │  POST /api/auth/verify                                 │    │
│  │  ├─ Verify ID token from client                        │    │
│  │  └─ Return user info                                   │    │
│  │                                                         │    │
│  │  GET /api/auth/user [@verify_token]                    │    │
│  │  ├─ Get authenticated user details                     │    │
│  │  └─ Return full user profile                           │    │
│  │                                                         │    │
│  │  POST /api/pois                                        │    │
│  │  ├─ Search location                                    │    │
│  │  └─ Return POIs                                        │    │
│  │                                                         │    │
│  │  POST /api/weather                                     │    │
│  │  ├─ Get weather data                                   │    │
│  │  └─ Return weather info                                │    │
│  │                                                         │    │
│  │  POST /api/translate                                   │    │
│  │  ├─ Translate text                                     │    │
│  │  └─ Return translation                                 │    │
│  └────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ API Calls
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    EXTERNAL SERVICES                             │
│  ┌─────────────────┐  ┌─────────────────┐  ┌────────────────┐  │
│  │   Nominatim     │  │  Overpass API   │  │  OpenWeather   │  │
│  │   (Geocoding)   │  │  (POIs)         │  │  (Weather)     │  │
│  └─────────────────┘  └─────────────────┘  └────────────────┘  │
│  ┌─────────────────┐                                            │
│  │ Google Translate│                                            │
│  │  (Translation)  │                                            │
│  └─────────────────┘                                            │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🔄 Authentication Flow

```
┌──────────┐                                         ┌──────────────┐
│  User    │                                         │   Firebase   │
│ Browser  │                                         │     Auth     │
└────┬─────┘                                         └──────┬───────┘
     │                                                       │
     │ 1. Click "Đăng nhập với Google"                     │
     │────────────────────────────────────────────────────► │
     │                                                       │
     │ 2. Redirect to Google OAuth                          │
     │ ◄────────────────────────────────────────────────────│
     │                                                       │
     │ 3. User selects Google account & grants permission   │
     │────────────────────────────────────────────────────► │
     │                                                       │
     │ 4. Return ID Token + User Info                       │
     │ ◄────────────────────────────────────────────────────│
     │                                                       │
┌────▼─────┐                                         ┌──────────────┐
│  Client  │                                         │    Flask     │
│JavaScript│                                         │   Backend    │
└────┬─────┘                                         └──────┬───────┘
     │                                                       │
     │ 5. POST /api/auth/verify                             │
     │    { idToken: "..." }                                │
     │──────────────────────────────────────────────────────►│
     │                                                       │
     │                                        ┌──────────────▼───────┐
     │                                        │  Firebase Admin SDK  │
     │                                        │  Verify Token        │
     │                                        └──────────────┬───────┘
     │                                                       │
     │ 6. Return verification result                        │
     │ ◄─────────────────────────────────────────────────────│
     │    { success: true, uid: "...", email: "..." }       │
     │                                                       │
     │ 7. Update UI - Show user profile                     │
     │                                                       │
```

---

## 📦 Data Flow

### Search Location Flow
```
User Input → Frontend → Flask Backend
                ↓
         Nominatim API (Geocoding)
                ↓
         Overpass API (POIs)
                ↓
         OpenWeather API (Weather)
                ↓
         Return to Frontend
                ↓
         Display on Map + UI
```

### Translation Flow
```
User Text → Frontend → Flask Backend
                ↓
         Google Translate API
                ↓
         Return Translation
                ↓
         Display Result
```

---

## 🔐 Security Layers

```
┌─────────────────────────────────────────────┐
│         Layer 1: Firebase Client SDK        │
│  - OAuth 2.0 with Google                    │
│  - Secure token generation                  │
│  - Auto token refresh                       │
└─────────────────────────────────────────────┘
                  ↓
┌─────────────────────────────────────────────┐
│         Layer 2: HTTPS Transport            │
│  - Encrypted communication                  │
│  - Secure token transmission                │
└─────────────────────────────────────────────┘
                  ↓
┌─────────────────────────────────────────────┐
│      Layer 3: Firebase Admin SDK            │
│  - Server-side token verification           │
│  - Validate token signature                 │
│  - Check token expiration                   │
└─────────────────────────────────────────────┘
                  ↓
┌─────────────────────────────────────────────┐
│         Layer 4: Flask Session              │
│  - Secure session management                │
│  - Secret key protection                    │
└─────────────────────────────────────────────┘
```

---

## 📂 File Responsibilities

```
app.py
├── Flask server setup
├── Firebase Admin initialization
├── Authentication routes
│   ├── /api/auth/verify - Verify tokens
│   └── /api/auth/user - Get user info
├── Feature routes
│   ├── /api/pois - Search locations
│   ├── /api/weather - Weather data
│   └── /api/translate - Translations
└── Helper functions

templates/index.html
├── HTML structure
├── CSS styling
│   ├── Modal styles
│   ├── Auth UI styles
│   └── User profile styles
├── Firebase SDK integration
│   ├── Firebase config
│   ├── Auth initialization
│   └── Google provider setup
└── JavaScript logic
    ├── Authentication functions
    ├── UI update functions
    ├── Map functions
    ├── API calls
    └── Event handlers

firebase-credentials.json
├── Service account credentials
├── Private keys
└── Project configuration
    ⚠️ KEEP SECURE - DO NOT COMMIT

requirements.txt
├── Flask
├── requests
├── googletrans
└── firebase-admin ← NEW
```

---

## 🎯 Component Interaction

```
┌──────────────────────────────────────────────────────────┐
│                      User Interface                       │
│                                                           │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌─────────┐ │
│  │   Auth   │  │   Map    │  │  Weather │  │Translate│ │
│  │  Button  │  │  Display │  │   Info   │  │  Box    │ │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬────┘ │
│       │             │               │              │      │
└───────┼─────────────┼───────────────┼──────────────┼──────┘
        │             │               │              │
        │             │               │              │
        ▼             ▼               ▼              ▼
┌───────────────────────────────────────────────────────────┐
│                   State Management                        │
│  ┌──────────────────────────────────────────────────┐    │
│  │  currentUser: null | { uid, email, displayName } │    │
│  │  map: Leaflet instance                           │    │
│  │  markers: Array of map markers                   │    │
│  └──────────────────────────────────────────────────┘    │
└───────────────────────────────────────────────────────────┘
        │
        ▼
┌───────────────────────────────────────────────────────────┐
│                   API Communication                       │
│  ┌─────────────┐  ┌─────────────┐  ┌──────────────┐     │
│  │  Firebase   │  │   Flask     │  │   External   │     │
│  │  Auth API   │  │   Backend   │  │   APIs       │     │
│  └─────────────┘  └─────────────┘  └──────────────┘     │
└───────────────────────────────────────────────────────────┘
```

---

## 🚀 Deployment Architecture (Future)

```
┌──────────────────────────────────────────────────────┐
│                   Production                          │
│                                                       │
│  ┌─────────────┐         ┌──────────────┐          │
│  │   Firebase  │         │    Heroku    │          │
│  │   Hosting   │────────►│   / Render   │          │
│  │  (Frontend) │         │   (Backend)  │          │
│  └─────────────┘         └──────────────┘          │
│                                                       │
│  ┌────────────────────────────────────────┐         │
│  │       Firebase Authentication          │         │
│  │       (Managed Service)                │         │
│  └────────────────────────────────────────┘         │
│                                                       │
│  ┌────────────────────────────────────────┐         │
│  │    Firestore Database (Optional)       │         │
│  │    - User preferences                  │         │
│  │    - Saved locations                   │         │
│  │    - Search history                    │         │
│  └────────────────────────────────────────┘         │
└──────────────────────────────────────────────────────┘
```

---

## 💡 Key Concepts

### 1. **Firebase Authentication**
- Handles user identity
- Manages OAuth flow with Google
- Generates secure ID tokens
- Auto-refreshes tokens

### 2. **Token-Based Auth**
- Stateless authentication
- JWT (JSON Web Tokens)
- Verified on both client and server
- Short-lived for security

### 3. **Session Management**
- Flask session for server-side state
- Firebase auth state for client-side
- Synchronized across both layers

### 4. **API Security**
- Token verification decorator
- Protected routes
- CORS handling
- Error handling

---

## 📊 Request/Response Examples

### Authentication Request
```javascript
// Frontend
POST /api/auth/verify
Content-Type: application/json

{
  "idToken": "eyJhbGciOiJSUzI1NiIsImtpZCI6Ij..."
}
```

### Authentication Response
```json
{
  "success": true,
  "uid": "firebase-user-id-123",
  "email": "user@gmail.com",
  "message": "Token verified successfully"
}
```

### Protected API Request
```javascript
// Frontend
GET /api/auth/user
Authorization: Bearer eyJhbGciOiJSUzI1NiIsImtpZCI6Ij...
```

### Protected API Response
```json
{
  "uid": "firebase-user-id-123",
  "email": "user@gmail.com",
  "displayName": "John Doe",
  "photoURL": "https://lh3.googleusercontent.com/...",
  "emailVerified": true
}
```

---

**Document Version:** 1.0  
**Last Updated:** December 8, 2024
