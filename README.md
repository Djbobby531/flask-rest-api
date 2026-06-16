# Flask Books REST API

A simple REST API built with Python and Flask to manage a collection of books.

## Prerequisites

- Python 3.8+
- pip

## Setup & Run

```bash
# Clone the repo
git clone https://github.com/diwakarjilakara/flask-rest-api.git
cd flask-rest-api

# Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate        # macOS/Linux
# venv\Scripts\activate         # Windows

# Install dependencies
pip install -r requirements.txt

# Start the server
python app.py
```

The API will be available at `http://127.0.0.1:5000`.

---

## Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/items` | List all books |
| GET | `/items/{id}` | Get a single book |
| POST | `/items` | Add a new book |
| PUT | `/items/{id}` | Update an existing book |
| DELETE | `/items/{id}` | Delete a book |

---

## Usage Examples (curl)

### List all books
```bash
curl http://127.0.0.1:5000/items
```

### Get a single book
```bash
curl http://127.0.0.1:5000/items/1
```

### Add a new book
```bash
curl -X POST http://127.0.0.1:5000/items \
  -H "Content-Type: application/json" \
  -d '{"title":"Brave New World","author":"Aldous Huxley","year":1932,"genre":"Dystopian"}'
```

### Update a book
```bash
curl -X PUT http://127.0.0.1:5000/items/1 \
  -H "Content-Type: application/json" \
  -d '{"genre":"Classic"}'
```

### Delete a book
```bash
curl -X DELETE http://127.0.0.1:5000/items/1
```

---

## Sample Response — GET /items

```json
{
  "count": 5,
  "items": [
    {"id": 1, "title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "year": 1925, "genre": "Novel"},
    ...
  ]
}
```

## Dataset

Seeded with 5 classic novels (in-memory store — data resets on server restart).
