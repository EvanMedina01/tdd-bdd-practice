"""
Book API Service Test Suite

Test cases can be run with:
    nosetests
    coverage report -m
"""
import os
import logging
from unittest import TestCase
from service import app
from service.models import db, Book
from tests.factories import BookFactory

DATABASE_URI = os.getenv(
    "DATABASE_URI", "sqlite:///test.db"
)
BASE_URL = "/books"

######################################################################
#  T E S T   C A S E S
######################################################################
class TestBookService(TestCase):
    """REST API Server Tests"""

    @classmethod
    def setUpClass(cls):
        """This runs once before the entire test suite"""
        app.config["TESTING"] = True
        app.config["DEBUG"] = False
        app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_URI
        app.logger.setLevel(logging.CRITICAL)
        Book.init_db(app)

    @classmethod
    def tearDownClass(cls):
        """This runs once after the entire test suite"""
        db.session.close()

    def setUp(self):
        """This runs before each test"""
        self.client = app.test_client()
        db.session.query(Book).delete()  # clean up the last tests
        db.session.commit()

    def tearDown(self):
        """This runs after each test"""
        db.session.remove()

    ######################################################################
    #  H E L P E R   M E T H O D S
    ######################################################################

    def _create_books(self, count):
        """Factory method to create books in bulk"""
        books = []
        for _ in range(count):
            test_book = BookFactory()
            response = self.client.post(BASE_URL, json=test_book.serialize())
            self.assertEqual(
                response.status_code, 201, "Could not create test book"
            )
            new_book = response.get_json()
            test_book.id = new_book["id"]
            books.append(test_book)
        return books

    ######################################################################
    #  T E S T   C A S E S
    ######################################################################

    def test_index(self):
        """It should call the home page"""
        resp = self.client.get("/")
        self.assertEqual(resp.status_code, 200)
        self.assertIn(b"Book REST API Service", resp.data)

    def test_create_book(self):
        """It should Create a new Book"""
        test_book = BookFactory()
        logging.debug("Test Book: %s", test_book.serialize())
        response = self.client.post(BASE_URL, json=test_book.serialize())
        self.assertEqual(response.status_code, 201)
        
        # Make sure location header is set
        location = response.headers.get("Location", None)
        self.assertIsNotNone(location)
        
        # Check the data is correct
        new_book = response.get_json()
        self.assertEqual(new_book["title"], test_book.title)
        self.assertEqual(new_book["author"], test_book.author)
        self.assertEqual(new_book["isbn"], test_book.isbn)
        self.assertEqual(new_book["category"], test_book.category)
        self.assertEqual(new_book["available"], test_book.available)
        
        # Check that the location header was correct
        response = self.client.get(location)
        self.assertEqual(response.status_code, 200)
        new_book = response.get_json()
        self.assertEqual(new_book["title"], test_book.title)
        self.assertEqual(new_book["author"], test_book.author)
        self.assertEqual(new_book["isbn"], test_book.isbn)
        self.assertEqual(new_book["category"], test_book.category)
        self.assertEqual(new_book["available"], test_book.available)

    def test_get_book(self):
        """It should Get a single Book"""
        # get the id of a book
        test_book = self._create_books(1)[0]
        response = self.client.get(f"{BASE_URL}/{test_book.id}")
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data["title"], test_book.title)

    def test_get_book_not_found(self):
        """It should not Get a Book thats not found"""
        response = self.client.get(f"{BASE_URL}/0")
        self.assertEqual(response.status_code, 404)
        data = response.get_json()
        logging.debug("Response data = %s", data)
        self.assertIn("was not found", data["message"])

    def test_update_book(self):
        """It should Update an existing Book"""
        # create a book to update
        test_book = BookFactory()
        response = self.client.post(BASE_URL, json=test_book.serialize())
        self.assertEqual(response.status_code, 201)

        # update the book
        new_book = response.get_json()
        logging.debug(new_book)
        new_book["category"] = "Mystery"
        response = self.client.put(f"{BASE_URL}/{new_book['id']}", json=new_book)
        self.assertEqual(response.status_code, 200)
        updated_book = response.get_json()
        self.assertEqual(updated_book["category"], "Mystery")

    def test_update_book_not_found(self):
        """It should not Update a Book that doesn't exist"""
        test_book = BookFactory()
        response = self.client.put(f"{BASE_URL}/0", json=test_book.serialize())
        self.assertEqual(response.status_code, 404)

    def test_delete_book(self):
        """It should Delete a Book"""
        test_book = self._create_books(1)[0]
        response = self.client.delete(f"{BASE_URL}/{test_book.id}")
        self.assertEqual(response.status_code, 204)
        self.assertEqual(len(response.data), 0)
        # make sure they are deleted
        response = self.client.get(f"{BASE_URL}/{test_book.id}")
        self.assertEqual(response.status_code, 404)

    def test_list_all_books(self):
        """It should Get a list of Books"""
        self._create_books(5)
        response = self.client.get(BASE_URL)
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(len(data), 5)

    def test_query_book_list_by_title(self):
        """It should Query Books by Title"""
        books = self._create_books(10)
        test_title = books[0].title
        title_books = [book for book in books if book.title == test_title]
        response = self.client.get(
            BASE_URL, query_string=f"title={test_title}"
        )
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(len(data), len(title_books))
        # check the data just to be sure
        for book in data:
            self.assertEqual(book["title"], test_title)

    def test_query_book_list_by_category(self):
        """It should Query Books by Category"""
        books = self._create_books(10)
        test_category = books[0].category
        category_books = [book for book in books if book.category == test_category]
        response = self.client.get(
            BASE_URL, query_string=f"category={test_category}"
        )
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(len(data), len(category_books))
        # check the data just to be sure
        for book in data:
            self.assertEqual(book["category"], test_category)

    def test_query_book_list_by_availability(self):
        """It should Query Books by Availability"""
        books = self._create_books(10)
        available_books = [book for book in books if book.available is True]
        unavailable_books = [book for book in books if book.available is False]
        response = self.client.get(
            BASE_URL, query_string="available=true"
        )
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(len(data), len(available_books))
        # check the data just to be sure
        for book in data:
            self.assertEqual(book["available"], True)
        
        response = self.client.get(
            BASE_URL, query_string="available=false"
        )
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(len(data), len(unavailable_books))
        # check the data just to be sure
        for book in data:
            self.assertEqual(book["available"], False)

    def test_unsupported_media_type(self):
        """It should return 415 Unsupported Media Type"""
        test_book = BookFactory()
        response = self.client.post(
            BASE_URL,
            json=test_book.serialize(),
            content_type="text/html"
        )
        self.assertEqual(response.status_code, 415)

    def test_method_not_allowed(self):
        """It should not allow an illegal method call"""
        response = self.client.patch(BASE_URL)
        self.assertEqual(response.status_code, 405)
