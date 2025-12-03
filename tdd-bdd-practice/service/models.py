"""
Models for Book Service

All of the models are stored in this module
"""
import logging
from flask_sqlalchemy import SQLAlchemy

logger = logging.getLogger("flask.app")

# Create the SQLAlchemy object to be initialized later in init_db()
db = SQLAlchemy()


class DataValidationError(Exception):
    """Used for an data validation errors when deserializing"""


class Book(db.Model):
    """
    Class that represents a Book
    """

    ##################################################
    # Table Schema
    ##################################################
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    author = db.Column(db.String(100), nullable=False)
    isbn = db.Column(db.String(20), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    available = db.Column(db.Boolean(), nullable=False, default=True)

    ##################################################
    # INSTANCE METHODS
    ##################################################

    def __repr__(self):
        return f"<Book {self.title} id=[{self.id}]>"

    def create(self):
        """
        Creates a Book to the database
        """
        logger.info("Creating %s", self.title)
        self.id = None  # pylint: disable=invalid-name
        db.session.add(self)
        db.session.commit()

    def update(self):
        """
        Updates a Book to the database
        """
        logger.info("Updating %s", self.title)
        if not self.id:
            raise DataValidationError("Update called with empty ID field")
        db.session.commit()

    def delete(self):
        """Removes a Book from the data store"""
        logger.info("Deleting %s", self.title)
        db.session.delete(self)
        db.session.commit()

    def serialize(self):
        """Serializes a Book into a dictionary"""
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "category": self.category,
            "available": self.available,
        }

    def deserialize(self, data):
        """
        Deserializes a Book from a dictionary

        Args:
            data (dict): A dictionary containing the resource data
        """
        try:
            self.title = data["title"]
            self.author = data["author"]
            self.isbn = data["isbn"]
            self.category = data["category"]
            if isinstance(data["available"], bool):
                self.available = data["available"]
            else:
                raise DataValidationError(
                    "Invalid type for boolean [available]: "
                    + str(type(data["available"]))
                )
        except KeyError as error:
            raise DataValidationError(
                "Invalid Book: missing " + error.args[0]
            ) from error
        except TypeError as error:
            raise DataValidationError(
                "Invalid Book: body of request contained bad or no data - "
                "Error message: " + str(error)
            ) from error
        return self

    ##################################################
    # CLASS METHODS
    ##################################################

    @classmethod
    def init_db(cls, app):
        """Initializes the database session"""
        logger.info("Initializing database")
        cls.app = app
        # This is where we initialize SQLAlchemy from the Flask app
        db.init_app(app)
        app.app_context().push()
        db.create_all()  # make our sqlalchemy tables

    @classmethod
    def all(cls):
        """Returns all of the Books in the database"""
        logger.info("Processing all Books")
        return cls.query.all()

    @classmethod
    def find(cls, book_id):
        """Finds a Book by it's ID"""
        logger.info("Processing lookup for id %s ...", book_id)
        return cls.query.get(book_id)

    @classmethod
    def find_by_title(cls, title):
        """Returns all Books with the given title

        Args:
            title (string): the title of the Books you want to match
        """
        logger.info("Processing title query for %s ...", title)
        return cls.query.filter(cls.title == title)

    @classmethod
    def find_by_category(cls, category):
        """Returns all Books with the given category

        Args:
            category (string): the category of the Books you want to match
        """
        logger.info("Processing category query for %s ...", category)
        return cls.query.filter(cls.category == category)

    @classmethod
    def find_by_availability(cls, available=True):
        """Returns all Books by their availability

        Args:
            available (boolean): True for books that are available
        """
        logger.info("Processing available query for %s ...", available)
        return cls.query.filter(cls.available == available)
