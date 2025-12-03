"""
Book Service

This service implements a REST API that allows you to Create, Read, Update
and Delete Books from the inventory of books in the BookStore
"""

from flask import jsonify, request, url_for, abort, render_template
from service.models import Book
from service import app


######################################################################
# GET INDEX
######################################################################
@app.route("/")
def index():
    """Root URL response - serves the UI"""
    return render_template("index.html")


######################################################################
# CREATE A NEW BOOK
######################################################################
@app.route("/books", methods=["POST"])
def create_books():
    """
    Creates a Book
    This endpoint will create a Book based the data in the body that is posted
    """
    app.logger.info("Request to create a book")
    check_content_type("application/json")
    
    book = Book()
    book.deserialize(request.get_json())
    book.create()
    
    message = book.serialize()
    location_url = url_for("get_books", book_id=book.id, _external=True)

    app.logger.info("Book with ID [%s] created.", book.id)
    return jsonify(message), 201, {"Location": location_url}


######################################################################
# READ A BOOK
######################################################################
@app.route("/books/<int:book_id>", methods=["GET"])
def get_books(book_id):
    """
    Retrieve a single Book

    This endpoint will return a Book based on it's id
    """
    app.logger.info("Request for book with id: %s", book_id)
    
    book = Book.find(book_id)
    if not book:
        abort(404, f"Book with id '{book_id}' was not found.")

    app.logger.info("Returning book: %s", book.title)
    return jsonify(book.serialize()), 200


######################################################################
# UPDATE AN EXISTING BOOK
######################################################################
@app.route("/books/<int:book_id>", methods=["PUT"])
def update_books(book_id):
    """
    Update a Book

    This endpoint will update a Book based the body that is posted
    """
    app.logger.info("Request to update book with id: %s", book_id)
    check_content_type("application/json")

    book = Book.find(book_id)
    if not book:
        abort(404, f"Book with id '{book_id}' was not found.")

    book.deserialize(request.get_json())
    book.id = book_id
    book.update()

    app.logger.info("Book with ID [%s] updated.", book.id)
    return jsonify(book.serialize()), 200


######################################################################
# DELETE A BOOK
######################################################################
@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_books(book_id):
    """
    Delete a Book

    This endpoint will delete a Book based the id specified in the path
    """
    app.logger.info("Request to delete book with id: %s", book_id)
    
    book = Book.find(book_id)
    if book:
        book.delete()

    app.logger.info("Book with ID [%s] delete complete.", book_id)
    return "", 204


######################################################################
# LIST ALL BOOKS
######################################################################
@app.route("/books", methods=["GET"])
def list_books():
    """Returns all of the Books"""
    app.logger.info("Request for book list")
    
    books = []
    
    # Parse any arguments from the query string
    title = request.args.get("title")
    category = request.args.get("category")
    available = request.args.get("available")
    
    if title:
        app.logger.info("Find by title: %s", title)
        books = Book.find_by_title(title)
    elif category:
        app.logger.info("Find by category: %s", category)
        books = Book.find_by_category(category)
    elif available:
        app.logger.info("Find by availability: %s", available)
        # Convert the string 'true' to boolean True
        available_value = available.lower() in ['true', '1', 't']
        books = Book.find_by_availability(available_value)
    else:
        app.logger.info("Find all")
        books = Book.all()

    results = [book.serialize() for book in books]
    app.logger.info("Returning %d books", len(results))
    return jsonify(results), 200


######################################################################
#  U T I L I T Y   F U N C T I O N S
######################################################################


def check_content_type(content_type):
    """Checks that the media type is correct"""
    if "Content-Type" not in request.headers:
        app.logger.error("No Content-Type specified.")
        abort(415, "Content-Type must be {}".format(content_type))

    if request.headers["Content-Type"] == content_type:
        return

    app.logger.error("Invalid Content-Type: %s", request.headers["Content-Type"])
    abort(415, "Content-Type must be {}".format(content_type))
