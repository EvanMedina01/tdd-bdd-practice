Feature: The book store service back-end
    As a Book Store Owner
    I need a RESTful catalog service
    So that I can keep track of all my books

Background:
    Given the following books
        | title                | author              | isbn              | category    | available |
        | To Kill a Mockingbird| Harper Lee          | 978-0-06-112008-4 | Fiction     | True      |
        | 1984                 | George Orwell       | 978-0-452-28423-4 | Fiction     | True      |
        | Sapiens              | Yuval Noah Harari   | 978-0-062-31609-7 | Non-Fiction | False     |
        | The Catcher in Rye   | J.D. Salinger       | 978-0-316-76948-0 | Fiction     | False     |
        | Educated             | Tara Westover       | 978-0-399-59050-4 | Biography   | True      |

Scenario: The server is running
    When I visit the "Home Page"
    Then I should see "Book REST API Service" in the title
    And I should not see "404 Not Found"

Scenario: Create a Book
    When I visit the "Home Page"
    And I set the "Title" to "The Great Gatsby"
    And I set the "Author" to "F. Scott Fitzgerald"
    And I set the "ISBN" to "978-0-7432-7356-5"
    And I select "Fiction" in the "Category" dropdown
    And I select "True" in the "Available" dropdown
    And I press the "Create" button
    Then I should see the message "Success"
    When I copy the "Id" field
    And I press the "Clear" button
    Then the "Id" field should be empty
    And the "Title" field should be empty
    And the "Author" field should be empty
    And the "ISBN" field should be empty
    When I paste the "Id" field
    And I press the "Retrieve" button
    Then I should see the message "Success"
    And I should see "The Great Gatsby" in the "Title" field
    And I should see "F. Scott Fitzgerald" in the "Author" field
    And I should see "978-0-7432-7356-5" in the "ISBN" field
    And I should see "Fiction" in the "Category" dropdown
    And I should see "True" in the "Available" dropdown

Scenario: Read a Book
    When I visit the "Home Page"
    And I set the "Title" to "1984"
    And I press the "Search" button
    Then I should see the message "Success"
    And I should see "1984" in the results
    And I should see "George Orwell" in the results
    When I copy the "Id" field
    And I press the "Clear" button
    And I paste the "Id" field
    And I press the "Retrieve" button
    Then I should see the message "Success"
    And I should see "1984" in the "Title" field
    And I should see "George Orwell" in the "Author" field

Scenario: Update a Book
    When I visit the "Home Page"
    And I set the "Title" to "Sapiens"
    And I press the "Search" button
    Then I should see the message "Success"
    And I should see "Sapiens" in the "Title" field
    And I should see "False" in the "Available" dropdown
    When I change "Available" to "True"
    And I press the "Update" button
    Then I should see the message "Success"
    When I copy the "Id" field
    And I press the "Clear" button
    And I paste the "Id" field
    And I press the "Retrieve" button
    Then I should see the message "Success"
    And I should see "True" in the "Available" dropdown

Scenario: Delete a Book
    When I visit the "Home Page"
    And I set the "Title" to "The Catcher in Rye"
    And I press the "Search" button
    Then I should see the message "Success"
    And I should see "The Catcher in Rye" in the "Title" field
    When I copy the "Id" field
    And I press the "Delete" button
    Then I should see the message "Book has been Deleted!"
    When I paste the "Id" field
    And I press the "Retrieve" button
    Then I should see the message "404 Not Found"

Scenario: List all books
    When I visit the "Home Page"
    And I press the "Search" button
    Then I should see the message "Success"
    And I should see "To Kill a Mockingbird" in the results
    And I should see "1984" in the results
    And I should see "Sapiens" in the results
    And I should see "The Catcher in Rye" in the results
    And I should see "Educated" in the results

Scenario: Search for Fiction books
    When I visit the "Home Page"
    And I select "Fiction" in the "Category" dropdown
    And I press the "Search" button
    Then I should see the message "Success"
    And I should see "To Kill a Mockingbird" in the results
    And I should see "1984" in the results
    And I should see "The Catcher in Rye" in the results
    And I should not see "Sapiens" in the results
    And I should not see "Educated" in the results

Scenario: Search for available books
    When I visit the "Home Page"
    And I select "True" in the "Available" dropdown
    And I press the "Search" button
    Then I should see the message "Success"
    And I should see "To Kill a Mockingbird" in the results
    And I should see "1984" in the results
    And I should see "Educated" in the results
    And I should not see "Sapiens" in the results
    And I should not see "The Catcher in Rye" in the results

Scenario: Search books by title
    When I visit the "Home Page"
    And I set the "Title" to "1984"
    And I press the "Search" button
    Then I should see the message "Success"
    And I should see "1984" in the results
    And I should not see "Sapiens" in the results
    And I should not see "Educated" in the results
