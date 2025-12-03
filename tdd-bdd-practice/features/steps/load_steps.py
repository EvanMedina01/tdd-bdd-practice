"""
Book Steps

Steps file for books.feature
"""
import requests
from behave import given

@given('the following books')
def step_impl(context):
    """Delete all Books and load new ones"""
    
    # List all of the books and delete them one by one
    rest_endpoint = f"{context.base_url}/books"
    context.resp = requests.get(rest_endpoint)
    assert(context.resp.status_code == 200)
    for book in context.resp.json():
        context.resp = requests.delete(f"{rest_endpoint}/{book['id']}")
        assert(context.resp.status_code == 204)
    
    # Load the database with new books
    for row in context.table:
        payload = {
            "title": row['title'],
            "author": row['author'],
            "isbn": row['isbn'],
            "category": row['category'],
            "available": row['available'] in ['True', 'true', '1']
        }
        context.resp = requests.post(rest_endpoint, json=payload)
        assert(context.resp.status_code == 201)
