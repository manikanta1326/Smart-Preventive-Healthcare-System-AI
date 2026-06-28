# 🩺 Smart Preventive Healthcare System AI

An AI-powered healthcare web application that helps users perform preliminary disease prediction based on symptoms. The system provides authentication, AI-assisted disease prediction, and an intuitive React-based user interface.

---

# Features

* 🔐 User Registration & Login
* 🔒 JWT Authentication
* 🔑 Secure Password Hashing (bcrypt)
* 🤖 AI Disease Prediction using Machine Learning
* 🩺 Symptom Checker
* 📊 Top Disease Predictions
* ⚡ Flask REST API
* 🎨 Modern React + Tailwind CSS Frontend
* 💾 SQLite Database

---

# Tech Stack

## Frontend

* React
* Vite
* Tailwind CSS
* React Router DOM
* Axios

## Backend

* Python
* Flask
* Flask-CORS
* Flask-SQLAlchemy
* Flask-Bcrypt
* Flask-JWT-Extended
* Pandas
* NumPy
* Scikit-learn
* Joblib

## Database

* SQLite

---

# Project Structure

```
Smart-Preventive-Healthcare-System-AI/
│
├── backend/
│   ├── app.py
│   ├── model/
│   ├── requirements.txt
│   ├── users.db
│   └── ...
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── ...
│
└── README.md
```

---

# Installation

## 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/Smart-Preventive-Healthcare-System-AI.git
```

```bash
cd Smart-Preventive-Healthcare-System-AI
```

---

# Backend Setup

Go to backend

```bash
cd backend
```

Create virtual environment

### Windows

```bash
python -m venv venv
```

Activate virtual environment

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run backend

```bash
python app.py
```

Backend runs at

```
http://127.0.0.1:5000
```

---

# Frontend Setup

Open another terminal

```bash
cd frontend
```

Install dependencies

```bash
npm install
```

Run frontend

```bash
npm run dev
```

Frontend runs at

```
http://localhost:5173
```

---

# Authentication

The project includes:

* User Registration
* User Login
* JWT Authentication
* Password Hashing
* Protected Routes

---

# Database

Database used:

```
SQLite
```

Database file

```
backend/users.db
```

The database is created automatically when the backend starts.

---

# AI Disease Prediction

The machine learning model predicts diseases from selected symptoms and returns:

* Predicted Disease
* Top 3 Disease Predictions
* Confidence Score
* Pattern Analysis
* Guidance Message

---

# API Endpoints

## Authentication

### Register

POST

```
/register
```

### Login

POST

```
/login
```

### Profile

GET

```
/profile
```

---

## Prediction

POST

```
/predict
```

---

# Required Python Packages

```
Flask
Flask-Cors
Flask-SQLAlchemy
Flask-Bcrypt
Flask-JWT-Extended
Pandas
NumPy
Scikit-learn
Joblib
```

---

# Required Node Packages

```
React
React Router DOM
Axios
Tailwind CSS
Vite
```

---

# Future Improvements

* Prediction History
* User Profile
* Forgot Password
* Email Verification
* Doctor Recommendation
* Medical Report Upload
* Cloud Database

---

# Author

Manikanta

---

# Disclaimer

This project is developed for educational purposes only.

The disease prediction provided by this application is a preliminary AI-assisted result and should not be considered a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare professional for medical concerns.
