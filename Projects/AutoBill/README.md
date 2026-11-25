# 🛒 AutoBill - Automated Supermarket Billing System

An AI-powered billing system for supermarkets that uses **YOLO object detection** to automatically identify products from a camera/image and generate bills with PDF export.

![AutoBill Demo](https://img.shields.io/badge/Status-Active-brightgreen) ![Node.js](https://img.shields.io/badge/Node.js-22-green) ![React](https://img.shields.io/badge/React-19-blue) ![Python](https://img.shields.io/badge/Python-3.13-yellow) ![MongoDB](https://img.shields.io/badge/MongoDB-Atlas-green)

---

## ✨ Features

- 🔐 **Admin Authentication** – Secure login with name + admin key
- 📷 **AI Product Detection** – Upload image or use live camera → YOLO detects fruits/vegetables automatically
- 🧾 **Smart Billing** – Auto-calculates quantities and prices from detected products
- 💳 **Payment Processing** – Mock payment with realistic card UI (no real gateway needed)
- 📄 **PDF Export** – Auto-downloads bill PDF after payment using Puppeteer
- 🌙 **Dark UI** – Modern glassmorphism design

---

## 🏗️ Project Architecture

```
AutoBill/
├── client/          → React + Vite (Frontend) — Port 5173
├── server/          → Node.js + Express (Backend) — Port 5000
└── ml_model/        → Python + FastAPI + YOLO (AI Service) — Port 8000
```

---

## ⚙️ Prerequisites

Make sure you have these installed:

| Tool | Version | Download |
|------|---------|----------|
| Node.js | v18+ | https://nodejs.org |
| Python | 3.10+ | https://python.org |
| Git | Latest | https://git-scm.com |
| MongoDB Atlas | Free Tier | https://mongodb.com/atlas |

---

## 🚀 Setup & Installation

### Step 1 — Clone the Repository

```bash
git clone https://github.com/rohitYaduvanshi/AutoBill.git
cd AutoBill
```

---

### Step 2 — MongoDB Atlas Setup (REQUIRED ⭐)

> **This step is mandatory. Every user must create their own MongoDB database.**

1. Go to **https://mongodb.com/atlas** → Create a FREE account
2. Create a **free cluster**
3. Go to **Database Access** → Click **"Add New Database User"**
   - Set a **username** and **password** (remember these!)
4. Go to **Network Access** → Click **"Add IP Address"** → Select **"Allow Access From Anywhere"** → Confirm
5. Go to **Clusters** → Click **"Connect"** → **"Drivers"** → Copy the connection string

Your connection string looks like:
```
mongodb+srv://yourUsername:yourPassword@cluster0.xxxxx.mongodb.net/
```

---

### Step 3 — Backend (Server) Setup

```bash
cd server
npm install
```

**Create `.env` file** inside the `server/` folder:

> ⚠️ Copy `server/.env.example` and rename it to `server/.env`

```env
PORT=5000
MONGODB_URI=mongodb+srv://yourUsername:yourPassword@cluster0.xxxxx.mongodb.net/autobill?appName=Cluster0
JWT_SECRET=any_random_secret_string_here
ML_SERVICE_URL=http://localhost:8000
MODEL_URL=http://localhost:8000
RAZORPAY_KEY_ID=rzp_test_your_key_id_here
RAZORPAY_KEY_SECRET=your_key_secret_here
```

> 📝 Replace `yourUsername` and `yourPassword` with YOUR OWN MongoDB Atlas credentials.

**Seed the product database** (adds fruits & vegetables with prices):
```bash
node seed-products.js
```

✅ You should see: `✅ 22 products seeded successfully!`

**Start the server:**
```bash
npm run dev
```

✅ You should see:
```
Server running on port 5000
DB connected
```

---

### Step 4 — Frontend (Client) Setup

```bash
cd client
npm install
```

**Create `.env` file** inside the `client/` folder:

> ⚠️ Copy `client/.env.example` and rename it to `client/.env`

```env
VITE_SERVER_URL=http://localhost:5000
```

**Start the frontend:**
```bash
npm run dev
```

✅ App opens at: **http://localhost:5173**

---

### Step 5 — ML Model (AI Service) Setup

```bash
cd ml_model
pip install fastapi uvicorn ultralytics python-multipart opencv-python-headless numpy Pillow
```

**Start the ML server:**
```bash
python -m uvicorn app:app --reload --port 8000
```

✅ You should see:
```
Uvicorn running on http://127.0.0.1:8000
Application startup complete.
```

---

### Step 6 — Create Your Admin Account

After all 3 services are running, create your admin user by running this in a new terminal:

**Windows (PowerShell):**
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/api/auth/create-admin" -Method POST -ContentType "application/json" -Body '{"name":"YourName","admin_key":"yourpassword123","admin_pin":"1234"}'
```

**Linux / Mac (Terminal):**
```bash
curl -X POST http://localhost:5000/api/auth/create-admin \
  -H "Content-Type: application/json" \
  -d '{"name":"YourName","admin_key":"yourpassword123","admin_pin":"1234"}'
```

> ⚠️ `admin_key` must be **minimum 8 characters** long.

---

## 🖥️ How to Use

### 1. Login
- Open **http://localhost:5173/login**
- Enter your **Name** and **Admin Key** (that you set in Step 6)
- Click **Login**

### 2. Create a Bill
- Click **"+ New Bill"** button
- Enter customer details (name, phone, email, address)
- Click **Save Bill**

### 3. Detect Products (AI)
- The left panel shows **live camera feed**
- Click **Capture** to take a photo OR click **Upload** to upload an image
- YOLO AI will detect fruits/vegetables automatically
- Detected items appear in the **Bill Summary** on the right

### 4. Finish & Pay
- Click **Finish** button when done scanning
- Click **💳 Pay Now** button
- Enter any card details (mock payment — any numbers work):
  - Card: `4111 1111 1111 1111`
  - Name: `Test User`
  - Expiry: `12/26`
  - CVV: `123`
- ✅ Payment success → **PDF bill auto-downloads!**

---

## 📦 Quick Start Summary

Open **3 separate terminals** and run:

| Terminal | Command | Directory | Port |
|----------|---------|-----------|------|
| 1 | `npm run dev` | `server/` | 5000 |
| 2 | `npm run dev` | `client/` | 5173 |
| 3 | `python -m uvicorn app:app --reload --port 8000` | `ml_model/` | 8000 |

---

## 🔧 Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React 19 + Vite + TailwindCSS |
| Backend | Node.js + Express + MongoDB |
| AI/ML | Python + FastAPI + YOLOv8 |
| PDF | Puppeteer |
| Auth | Cookie-based sessions |

---

## ❓ Troubleshooting

### ❌ `bad auth: authentication failed`
- You haven't created your `.env` file OR your MongoDB credentials are wrong
- Make sure you created `server/.env` with YOUR OWN MongoDB Atlas URI
- Check username and password in your Atlas connection string

### ❌ `DB connected` not showing
- Make sure Network Access in Atlas allows all IPs (`0.0.0.0/0`)
- Check that your MongoDB URI is correct in `server/.env`

### ❌ ML Model not detecting products
- Make sure `ml_model/model/weights/best.pt` exists
- Start uvicorn from inside the `ml_model/` directory
- Make sure `MODEL_URL=http://localhost:8000` is in `server/.env`

### ❌ Login not working
- Make sure you ran the create-admin API first (Step 6)
- `admin_key` must be minimum 8 characters

### ❌ PDF not downloading
- Run: `cd server && npm install puppeteer`

---

## 📄 License

MIT License — Free to use and modify.

---

## 👨‍💻 Author

**rohitYaduvanshi** — [github.com/rohitYaduvanshi](https://github.com/rohitYaduvanshi)