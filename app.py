from flask import Flask, jsonify, request, abort

app = Flask(__name__)

# In-memory store seeded with sample book data
books = [
    {"id": 1, "title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "year": 1925, "genre": "Novel"},
    {"id": 2, "title": "To Kill a Mockingbird", "author": "Harper Lee", "year": 1960, "genre": "Fiction"},
    {"id": 3, "title": "1984", "author": "George Orwell", "year": 1949, "genre": "Dystopian"},
    {"id": 4, "title": "Pride and Prejudice", "author": "Jane Austen", "year": 1813, "genre": "Romance"},
    {"id": 5, "title": "The Catcher in the Rye", "author": "J.D. Salinger", "year": 1951, "genre": "Fiction"},
]
next_id = 6


def find_book(book_id):
    return next((b for b in books if b["id"] == book_id), None)


@app.get("/items")
def get_items():
    return jsonify({"count": len(books), "items": books})


@app.get("/items/<int:item_id>")
def get_item(item_id):
    book = find_book(item_id)
    if not book:
        abort(404, description=f"Item with id {item_id} not found.")
    return jsonify(book)


@app.post("/items")
def create_item():
    global next_id
    data = request.get_json(silent=True)
    if not data:
        abort(400, description="Request body must be JSON.")
    required = {"title", "author", "year", "genre"}
    missing = required - data.keys()
    if missing:
        abort(400, description=f"Missing required fields: {', '.join(sorted(missing))}")
    book = {
        "id": next_id,
        "title": str(data["title"]),
        "author": str(data["author"]),
        "year": int(data["year"]),
        "genre": str(data["genre"]),
    }
    books.append(book)
    next_id += 1
    return jsonify(book), 201


@app.put("/items/<int:item_id>")
def update_item(item_id):
    book = find_book(item_id)
    if not book:
        abort(404, description=f"Item with id {item_id} not found.")
    data = request.get_json(silent=True)
    if not data:
        abort(400, description="Request body must be JSON.")
    for field in ("title", "author", "genre"):
        if field in data:
            book[field] = str(data[field])
    if "year" in data:
        book["year"] = int(data["year"])
    return jsonify(book)


@app.delete("/items/<int:item_id>")
def delete_item(item_id):
    book = find_book(item_id)
    if not book:
        abort(404, description=f"Item with id {item_id} not found.")
    books.remove(book)
    return jsonify({"message": f"Item {item_id} deleted."}), 200


@app.errorhandler(400)
@app.errorhandler(404)
def http_error(e):
    return jsonify({"error": str(e.description)}), e.code


if __name__ == "__main__":
    app.run(debug=True, port=5000)
