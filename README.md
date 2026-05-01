# 🛡️ SafePay — AI-Powered Fintech Safety System

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-4285F4?style=flat-square&logo=google&logoColor=white)
![Status](https://img.shields.io/badge/Status-Live-brightgreen?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

> A real-time payment fraud detection system that classifies transactions as **ALLOW**, **REVIEW**, or **BLOCK** — with factor-level explainability and QR code UPI fraud scanning.

🔗 **Live Demo:** [safepay.streamlit.app](https://safepay.streamlit.app)

---

## 📌 What is SafePay?

SafePay is an AI-powered fintech safety system that helps detect fraudulent payment activity in real time. It combines a rule-based and AI-driven decision pipeline with QR code scanning to protect users from UPI fraud — providing not just a verdict, but a clear explanation of *why* a transaction was flagged.

---

## ✨ Features

### 🔍 Real-Time Fraud Detection
- Analyses payment transactions instantly
- Returns a 3-tier decision: **ALLOW** ✅ / **REVIEW** ⚠️ / **BLOCK** 🚫
- Each decision comes with **factor-level explainability** — shows exactly which signals triggered the result

### 📷 QR Code Fraud Scanner
- Scan any UPI QR code using your camera or upload an image
- Decodes QR data using **Pyzbar** and **PIL**
- Classifies the UPI transaction destination as:
  - ✅ **Safe** — verified merchant
  - ⚠️ **Suspicious** — needs review
  - 🚫 **Risky** — likely fraudulent

### 🤖 AI-Powered Reasoning
- Powered by **Google Gemini API** for intelligent transaction analysis
- Explains fraud indicators in plain language — not just a score

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core language |
| Streamlit | Web app UI and deployment |
| Google Gemini API | AI-based fraud reasoning and explainability |
| Pyzbar | QR code decoding |
| PIL (Pillow) | Image processing for QR scanning |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- A Google Gemini API key — get one free at [aistudio.google.com](https://aistudio.google.com)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/safepay.git
cd safepay

# 2. Install dependencies
pip install -r requirements.txt

# 3. Add your Gemini API key
# Create a file: .streamlit/secrets.toml
# Add this line:
GEMINI_API_KEY = "your-api-key-here"

# 4. Run the app
streamlit run app.py
```

### Dependencies

```
streamlit
google-generativeai
pyzbar
Pillow
```

---

## 📁 Project Structure

```
safepay/
├── app.py                  # Main Streamlit application
├── fraud_detector.py       # Transaction fraud detection logic
├── qr_scanner.py           # QR code decode and classification
├── requirements.txt        # Project dependencies
├── .streamlit/
│   └── secrets.toml        # API keys (not committed to Git)
└── README.md
```

---

## 🧠 How It Works

### Transaction Fraud Detection
```
User inputs transaction details
        ↓
Gemini API analyses patterns and risk signals
        ↓
Decision pipeline runs → ALLOW / REVIEW / BLOCK
        ↓
Explainability layer shows which factors caused the decision
```

### QR Code Scanner
```
User uploads QR image or scans live
        ↓
PIL processes the image
        ↓
Pyzbar decodes the QR data (UPI ID, merchant name, amount)
        ↓
AI classifies the destination → Safe / Suspicious / Risky
```

---

## 📊 Decision Pipeline

| Decision | Meaning | Action |
|---|---|---|
| ✅ ALLOW | Transaction looks legitimate | Proceed normally |
| ⚠️ REVIEW | Suspicious signals detected | Manual review recommended |
| 🚫 BLOCK | High fraud probability | Transaction blocked |

---

## 🔐 Security Note

This app does **not** store any transaction data or QR code content. All analysis is done in real time and nothing is persisted beyond the session.

---

## 🙋 About

Built by **[Mansi Upadhyay]**
as part of a personal fintech AI project — July 2025

- 🔗 Live App: [safepay.streamlit.app](https://safepay.streamlit.app)



## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
