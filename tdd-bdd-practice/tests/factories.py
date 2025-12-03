"""
Test Factory to make fake objects for testing
"""
import factory
from factory.fuzzy import FuzzyChoice
from service.models import Book


class BookFactory(factory.Factory):
    """Creates fake books for testing"""

    class Meta:
        """Maps factory to data model"""
        model = Book

    id = factory.Sequence(lambda n: n)
    title = factory.Faker("sentence", nb_words=4)
    author = factory.Faker("name")
    isbn = factory.Faker("isbn13")
    category = FuzzyChoice(
        choices=["Fiction", "Non-Fiction", "Science", "History", "Biography", "Mystery"]
    )
    available = FuzzyChoice(choices=[True, False])
