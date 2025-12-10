# FastAPI Demo

A modern FastAPI application with a clean project structure.

## Setup

### 1. Create Virtual Environment

```bash
python -m venv venv
```

### 2. Activate Virtual Environment

**Windows:**

```bash
.\venv\Scripts\activate
```

**Linux/Mac:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Server

```bash
uvicorn main:app --reload
```

The API will be available at: http://127.0.0.1:8000

## API Documentation

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## Endpoints

| Method | Endpoint      | Description     |
| ------ | ------------- | --------------- |
| GET    | `/`           | Welcome message |
| GET    | `/health`     | Health check    |
| GET    | `/items`      | List all items  |
| GET    | `/items/{id}` | Get item by ID  |
| POST   | `/items`      | Create new item |
| PUT    | `/items/{id}` | Update item     |
| DELETE | `/items/{id}` | Delete item     |
