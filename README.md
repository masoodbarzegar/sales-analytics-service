# Sales Analytics & Reporting Service 🚀

A production-style backend service built with FastAPI that ingests, processes, stores, and reports order data.

This project demonstrates real-world backend patterns including data ingestion, transformation, persistence, reporting, and export.

---

## ✨ Features

- 🔄 Sync orders from external source (mock API)
- 🧠 Data processing and transformation layer
- 💾 SQLite database with SQLAlchemy
- 📊 Summary reporting (aggregations)
- 📄 CSV export for reporting
- 🌐 REST API with FastAPI
- 🐳 Dockerized for easy deployment

---

## 🧱 Tech Stack

- Python 3.11
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite
- Docker

---

## 🧠 Architecture

The project follows a clean layered architecture:

Route → Service → Repository → Database

- **Routes**: Handle HTTP requests/responses
- **Services**: Business logic & data processing
- **Repositories**: Database access layer
- **Utils**: Reusable helpers (e.g., CSV export)

---

## 📁 Project Structure

app/
├── api/
│   ├── routes/
│   └── router.py
├── db/
│   ├── models.py
│   ├── session.py
│   └── deps.py
├── repositories/
├── services/
├── utils/
└── main.py

data/
└── mock_orders.json

---

## 🚀 Running Locally

### 1. Clone the repo
```bash
git clone <your-repo-url>
cd sales-analytics-service
```

### 2. Create virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
uvicorn app.main:app --reload
```

### 5. Open API docs
http://127.0.0.1:8000/docs

---

## 🐳 Running with Docker

### Build image
```bash
docker build -t sales-api .
```

### Run container
```bash
docker run -p 8000:8000 sales-api
```

### Access API
http://localhost:8000/docs

---

## 📌 API Endpoints

### Sync Orders
POST /sync/orders  
Fetches orders from mock data source and stores them in the database.

---

### List Orders
GET /orders  
Returns all stored orders.

---

### Summary Report
GET /reports/summary  
Returns:
- total orders
- total revenue
- average order value
- revenue by status

---

### Export CSV
GET /reports/export  
Downloads orders as a CSV file.

---

## 🧪 Example Workflow

1. Sync data:
POST /sync/orders

2. Fetch orders:
GET /orders

3. Get report:
GET /reports/summary

4. Export CSV:
GET /reports/export

---

## 🎯 Key Learnings

- Designing layered backend architecture
- Separating concerns (routes, services, repositories)
- Handling data ingestion and transformation
- Implementing aggregation logic
- Exporting structured data
- Containerizing applications with Docker

---

## 📌 Future Improvements

- Add filtering (e.g., /orders?status=paid)
- Add pagination for large datasets
- Replace SQLite with PostgreSQL
- Add background jobs for scheduled sync
- Add authentication

---

## 👨‍💻  Author

Built as a practical backend project to demonstrate production-style development with FastAPI.

