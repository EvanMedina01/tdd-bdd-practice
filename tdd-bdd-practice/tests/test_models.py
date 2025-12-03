"""
Test cases for Book Model

Test cases can be run with:
    nosetests
    coverage report -m
"""
import os
import logging
from unittest import TestCase
from service.models import Book, DataValidationError, db
from service import app
from tests.factories import BookFactory

DATABASE_URI = os.getenv(
    "DATABASE_URI", "sqlite:///test.db"
)

######################################################################
#  B O O K   M O D E L   T E S T   C A S E S
######################################################################
class TestBookModel(TestCase):
    """Test Cases for Book Model"""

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
        db.session.query(Book).delete()  # clean up the last tests
        db.session.commit()

    def tearDown(self):
        """This runs after each test"""
        db.session.remove()

    ######################################################################
    #  T E S T   C A S E S
    ######################################################################

    def test_create_a_book(self):
        """It should Create a book and assert that it exists"""
        book = Book(
            title="The Great Gatsby",
            author="F. Scott Fitzgerald",
            isbn="978-0-7432-7356-5",
            category="Fiction",
            available=True
        )
        self.assertEqual(str(book), "<Book The Great Gatsby id=[None]>")
        self.assertTrue(book is not None)
        self.assertEqual(book.id, None)
        self.assertEqual(book.title, "The Great Gatsby")
        self.assertEqual(book.author, "F. Scott Fitzgerald")
        self.assertEqual(book.isbn, "978-0-7432-7356-5")
        self.assertEqual(book.category, "Fiction")
        self.assertEqual(book.available, True)

    def test_add_a_book(self):
        """It should Create a book and add it to the database"""
        books = Book.all()
        self.assertEqual(books, [])
        book = BookFactory()
        book.id = None
        book.create()
        # Assert that it was assigned an id and shows up in the database
        self.assertIsNotNone(book.id)
        books = Book.all()
        self.assertEqual(len(books), 1)

    def test_read_a_book(self):
        """It should Read a Book"""
        book = BookFactory()
        book.id = None
        book.create()
        self.assertIsNotNone(book.id)
        # Fetch it back
        found_book = Book.find(book.id)
        self.assertEqual(found_book.id, book.id)
        self.assertEqual(found_book.title, book.title)
        self.assertEqual(found_book.author, book.author)
        self.assertEqual(found_book.isbn, book.isbn)
        self.assertEqual(found_book.category, book.category)
        self.assertEqual(found_book.available, book.available)

    def test_update_a_book(self):
        """It should Update a Book"""
        book = BookFactory()
        book.id = None
        book.create()
        self.assertIsNotNone(book.id)
        # Change it and save it
        book.category = "Mystery"
        original_id = book.id
        book.update()
        self.assertEqual(book.id, original_id)
        self.assertEqual(book.category, "Mystery")
        # Fetch it back and make sure the id hasn't changed
        # but the data did change
        books = Book.all()
        self.assertEqual(len(books), 1)
        self.assertEqual(books[0].id, original_id)
        self.assertEqual(books[0].category, "Mystery")

    def test_update_no_id(self):
        """It should not Update a Book with no id"""
        book = BookFactory()
        book.id = None
        self.assertRaises(DataValidationError, book.update)

    def test_delete_a_book(self):
        """It should Delete a Book"""
        book = BookFactory()
        book.id = None
        book.create()
        self.assertEqual(len(Book.all()), 1)
        # delete the book and make sure it isn't in the database
        book.delete()
        self.assertEqual(len(Book.all()), 0)

    def test_list_all_books(self):
        """It should List all Books in the database"""
        books = Book.all()
        self.assertEqual(books, [])
        # Create 5 Books
        for _ in range(5):
            book = BookFactory()
            book.create()
        # See if we get back 5 books
        books = Book.all()
        self.assertEqual(len(books), 5)

    def test_serialize_a_book(self):
        """It should serialize a Book"""
        book = BookFactory()
        data = book.serialize()
        self.assertNotEqual(data, None)
        self.assertIn("id", data)
        self.assertEqual(data["id"], book.id)
        self.assertIn("title", data)
        self.assertEqual(data["title"], book.title)
        self.assertIn("author", data)
        self.assertEqual(data["author"], book.author)
        self.assertIn("isbn", data)
        self.assertEqual(data["isbn"], book.isbn)
        self.assertIn("category", data)
        self.assertEqual(data["category"], book.category)
        self.assertIn("available", data)
        self.assertEqual(data["available"], book.available)

    def test_deserialize_a_book(self):
        """It should de-serialize a Book"""
        data = BookFactory().serialize()
        book = Book()
        book.deserialize(data)
        self.assertNotEqual(book, None)
        self.assertEqual(book.id, None)
        self.assertEqual(book.title, data["title"])
        self.assertEqual(book.author, data["author"])
        self.assertEqual(book.isbn, data["isbn"])
        self.assertEqual(book.category, data["category"])
        self.assertEqual(book.available, data["available"])

    def test_deserialize_missing_data(self):
        """It should not deserialize a Book with missing data"""
        data = {"id": 1, "title": "Book Title", "author": "Author Name"}
        book = Book()
        self.assertRaises(DataValidationError, book.deserialize, data)

    def test_deserialize_bad_data(self):
        """It should not deserialize bad data"""
        data = "this is not a dictionary"
        book = Book()
        self.assertRaises(DataValidationError, book.deserialize, data)

    def test_deserialize_bad_available(self):
        """It should not deserialize a bad available attribute"""
        test_book = BookFactory()
        data = test_book.serialize()
        data["available"] = "true"  # wrong case
        book = Book()
        self.assertRaises(DataValidationError, book.deserialize, data)

    def test_find_book(self):
        """It should Find a Book by ID"""
        books = BookFactory.create_batch(5)
        for book in books:
            book.create()
        logging.debug(books)
        # make sure they got saved
        self.assertEqual(len(Book.all()), 5)
        # find the 2nd book in the list
        book = Book.find(books[1].id)
        self.assertIsNot(book, None)
        self.assertEqual(book.id, books[1].id)
        self.assertEqual(book.title, books[1].title)
        self.assertEqual(book.author, books[1].author)
        self.assertEqual(book.isbn, books[1].isbn)
        self.assertEqual(book.category, books[1].category)
        self.assertEqual(book.available, books[1].available)

    def test_find_by_title(self):
        """It should Find Books by Title"""
        books = BookFactory.create_batch(10)
        for book in books:
            book.create()
        title = books[0].title
        count = len([book for book in books if book.title == title])
        found = Book.find_by_title(title)
        self.assertEqual(found.count(), count)
        for book in found:
            self.assertEqual(book.title, title)

    def test_find_by_category(self):
        """It should Find Books by Category"""
        books = BookFactory.create_batch(10)
        for book in books:
            book.create()
        category = books[0].category
        count = len([book for book in books if book.category == category])
        found = Book.find_by_category(category)
        self.assertEqual(found.count(), count)
        for book in found:
            self.assertEqual(book.category, category)

    def test_find_by_availability(self):
        """It should Find Books by Availability"""
        books = BookFactory.create_batch(10)
        for book in books:
            book.create()
        available = books[0].available
        count = len([book for book in books if book.available == available])
        found = Book.find_by_availability(available)
        self.assertEqual(found.count(), count)
        for book in found:
            self.assertEqual(book.available, available)
