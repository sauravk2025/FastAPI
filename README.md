# ⚡ FastAPI CRUD Operations

This repository contains Python files demonstrating the **basic CRUD operations** (Create, Read, Update, Delete) using **FastAPI** — a modern and fast web framework for building APIs with Python 3.6+.

The examples are simple, beginner-friendly, and ideal for understanding how FastAPI handles route creation, request handling, and data manipulation.

---

## 🚀 Features

- Create new items via POST requests
- Read items via GET requests
- Update items via PUT/PATCH requests
- Delete items via DELETE requests
- Use of Pydantic models for request/response validation
- FastAPI interactive docs (Swagger UI and ReDoc)

---

## 🛠 Tech Stack

- Python 3.6+
- FastAPI
- Uvicorn (for local development server)
- Pydantic (data validation)
- (Optional) SQLAlchemy / in-memory dictionary for data store

---

## 🧪 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/fastapi-crud.git
cd fastapi-crud
```
### 2. Install Dependencies

pip install fastapi uvicorn
(If using databases or SQLAlchemy, install them as needed.)

### 3. Run the FastAPI App

uvicorn main:app --reload
Replace main with your actual Python filename (without .py) that contains app = FastAPI().

### 4. Explore the API

Swagger UI: http://localhost:8000/docs

ReDoc: http://localhost:8000/redoc

### 📁 Example Files
main.py – FastAPI app with basic CRUD routes

models.py – (optional) Pydantic or SQLAlchemy models

database.py – (optional) simulated or real database logic

📚 Learning Resources
FastAPI Documentation

Pydantic Docs

Uvicorn Docs

### 🙌 Contributing
Feel free to fork this repository and contribute more examples, database integrations, or improvements via pull requests!

