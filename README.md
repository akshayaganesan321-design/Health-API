# Health API

A simple REST API built using **FastAPI** and Python.

## Features

- Welcome message endpoint
- Health check endpoint
- About endpoint
- Automatic API documentation using Swagger UI

## Technologies Used

- Python
- FastAPI
- Uvicorn

## Project Structure

```text
Health-API/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/akshayagan321-design/Health-API.git
```

### 2. Navigate to the Project

```bash
cd Health-API
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows:**

```powershell
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
uvicorn main:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Health status |
| GET | `/about` | Application information |

## API Documentation

After running the application, open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Author

Akshaya Shree G

B.Tech – Artificial Intelligence and Data Science