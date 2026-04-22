<h1 align="center">📄 Advanced Document Intelligence Platform</h1>

<p align="center">
  <strong>An end-to-end, LLM-powered Document Intelligence System utilizing Retrieval-Augmented Generation (RAG).</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" />
  <img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white" />
  <img src="https://img.shields.io/badge/LangChain-121212?style=for-the-badge&logo=chainlink&logoColor=white" />
  <img src="https://img.shields.io/badge/MySQL-005C84?style=for-the-badge&logo=mysql&logoColor=white" />
  <img src="https://img.shields.io/badge/Docker-2CA5E0?style=for-the-badge&logo=docker&logoColor=white" />
</p>

---

This system extracts, indexes, and intelligently answers questions from uploaded documents using advanced Retrieval-Augmented Generation (RAG) pipelines. It supports multi-modal document analysis ranging from text parsing to Optical Character Recognition (OCR) and visual processing via Groq LLMs.

<img width="100%" alt="image" src="https://github.com/user-attachments/assets/3f824cb0-ffd0-4533-9456-4c5ca7dc09b9" />

## 🏗️ Architecture Overview

1. **User (React UI)** ➡️ Uploads Document / Submits Query
2. **Text / OCR Extraction** ➡️ Tesseract OCR / PyPDF
3. **Data Chunking** ➡️ LangChain integrations
4. **Vector Embeddings** ➡️ MiniLM-L6-v2 local embeddings
5. **Vector Search** ➡️ MySQL Relational/Vector Storage
6. **LLM Inference** ➡️ Groq API (`llama3-8b-8192` for text & `llama-3.2-11b-vision-preview` for images)

---

## 📦 Tech Stack

### 🎨 Frontend (User Layer)
- **React.js (Vite)**
- Modern UI with modular chat interfaces, file uploads, and workspace isolation.

### 🔍 Document Processing Layer
- **Tesseract OCR:** Extracts text from images and scanned records.
- **PyMuPDF:** Parses structured PDF content.
- **Custom Chunking Strategy:** Splits text for isolated multi-modal context handling.

### 🧠 Groq LLM & RAG Integration
- **Text Queries:** Uses high-speed inference on `llama3-8b-8192` through LangChain.
- **Visual Image Q&A:** Decodes visual matrices via `llama-3.2-11b-vision-preview` for direct inline reasoning. 

### 🗄️ Database
- **MySQL Database:** Local persistence for logs, unstructured JSON blob states, and vector embeddings.

---

## ⚡ Features
- ✅ Upload PDFs, DOCX, and common Image assets.
- ✅ OCR text extraction for scanned documentation.
- ✅ Custom isolated Workspaces.
- ✅ Conversational Memory context-aware chat.
- ✅ Dynamic LLM vision processing.

---

## 🚀 Setup Guide

### 🔑 Environment Variables
You must set up your API keys and Passwords before running the project. 

Rename the provided `.env.example` file to `.env` in the root directory:
```bash
cp .env.example .env
```
Update the `.env` with your secure values:
```env
GROQ_API_KEY=your_groq_api_key_here
DB_PASSWORD=your_mysql_password
MYSQL_ROOT_PASSWORD=your_mysql_root_password
ADMIN_PASSWORD=your_custom_admin_portal_password
```

---

### Option 1: Running with Docker (Recommended)
This approach automatically provisions your databases, backend servers, and Nginx orchestrators.

1. Install [Docker](https://www.docker.com/).
2. From the root directory:
   ```bash
   docker-compose up --build
   ```
3. Visit `http://localhost` in your browser.

---

### Option 2: Manual Local Setup
If you do not want to use Docker, ensure you have **MySQL Database installed and running** locally on port `3306` with an existing `pdf_qa` schema.

**1. Start the Flask Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Install Python requirements
pip install -r requirements.txt

# Start Server
cd src
python flaskAPI/index.py
```

**2. Start the React Frontend:**
```bash
cd frontend

# Install Node requirements
npm install

# Point the build to the local flask server
echo "VITE_BACKEND_URL=http://localhost:5000" > .env.local

# Run Dev Server
npm run dev
```

Navigate to `http://localhost:5173`.

---

## 📡 Core API Modules
| Route | Method | Description |
|-----------|-----------|-----------|
| `/files/upload` | POST | Upload documents locally or by URL |
| `/chat/qa` | POST | RAG LLM query endpoint |
| `/workspaces` | GET/POST | Create & Fetch isolated RAG spaces |
| `/auth/validate`| POST | Authenticate admin portal with Secret Key |
