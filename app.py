from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory book list (simple & zero database setup)
books = [
    {"id": 1, "title": "Operating System Concepts", "author": "Abraham Silberschatz", "status": "Available"},
    {"id": 2, "title": "Clean Code", "author": "Robert C. Martin", "status": "Available"}
]

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        if title and author:
            new_id = len(books) + 1
            books.append({"id": new_id, "title": title, "author": author, "status": "Available"})
        return redirect(url_for("index"))
    return render_template("index.html", books=books)

@app.route("/delete/<int:book_id>")
def delete_book(book_id):
    global books
    books = [b for b in books if b["id"] != book_id]
    return redirect(url_for("index"))

@app.route("/health")
def health():
    return {"status": "OK", "total_books": len(books)}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)