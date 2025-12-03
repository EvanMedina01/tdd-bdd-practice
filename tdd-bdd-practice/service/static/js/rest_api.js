$(function () {

    // ****************************************
    //  U T I L I T Y   F U N C T I O N S
    // ****************************************

    // Updates the form with data from the response
    function update_form_data(res) {
        $("#book_id").val(res.id);
        $("#book_title").val(res.title);
        $("#book_author").val(res.author);
        $("#book_isbn").val(res.isbn);
        $("#book_category").val(res.category);
        if (res.available === true) {
            $("#book_available").val("True");
        } else {
            $("#book_available").val("False");
        }
    }

    /// Clears all form fields
    function clear_form_data() {
        $("#book_id").val("");
        $("#book_title").val("");
        $("#book_author").val("");
        $("#book_isbn").val("");
        $("#book_category").val("");
        $("#book_available").val("");
    }

    // Updates the flash message area
    function flash_message(message) {
        $("#flash_message").empty();
        $("#flash_message").append(message);
        $("#flash_message").show();
    }

    // ****************************************
    // Create a Book
    // ****************************************

    $("#create-btn").click(function () {

        let title = $("#book_title").val();
        let author = $("#book_author").val();
        let isbn = $("#book_isbn").val();
        let category = $("#book_category").val();
        let available = $("#book_available").val() == "True";

        let data = {
            "title": title,
            "author": author,
            "isbn": isbn,
            "category": category,
            "available": available
        };

        $("#flash_message").empty();
        
        let ajax = $.ajax({
            type: "POST",
            url: "/books",
            contentType: "application/json",
            data: JSON.stringify(data),
        });

        ajax.done(function(res){
            update_form_data(res)
            flash_message("Success")
        });

        ajax.fail(function(res){
            flash_message(res.responseJSON.message)
        });
    });


    // ****************************************
    // Update a Book
    // ****************************************

    $("#update-btn").click(function () {

        let book_id = $("#book_id").val();
        let title = $("#book_title").val();
        let author = $("#book_author").val();
        let isbn = $("#book_isbn").val();
        let category = $("#book_category").val();
        let available = $("#book_available").val() == "True";

        let data = {
            "title": title,
            "author": author,
            "isbn": isbn,
            "category": category,
            "available": available
        };

        $("#flash_message").empty();

        let ajax = $.ajax({
                type: "PUT",
                url: `/books/${book_id}`,
                contentType: "application/json",
                data: JSON.stringify(data)
            })

        ajax.done(function(res){
            update_form_data(res)
            flash_message("Success")
        });

        ajax.fail(function(res){
            flash_message(res.responseJSON.message)
        });

    });

    // ****************************************
    // Retrieve a Book
    // ****************************************

    $("#retrieve-btn").click(function () {

        let book_id = $("#book_id").val();

        $("#flash_message").empty();

        let ajax = $.ajax({
            type: "GET",
            url: `/books/${book_id}`,
            contentType: "application/json",
            data: ''
        })

        ajax.done(function(res){
            update_form_data(res)
            flash_message("Success")
        });

        ajax.fail(function(res){
            clear_form_data()
            flash_message(res.responseJSON.message)
        });

    });

    // ****************************************
    // Delete a Book
    // ****************************************

    $("#delete-btn").click(function () {

        let book_id = $("#book_id").val();

        $("#flash_message").empty();

        let ajax = $.ajax({
            type: "DELETE",
            url: `/books/${book_id}`,
            contentType: "application/json",
            data: '',
        })

        ajax.done(function(res){
            clear_form_data()
            flash_message("Book has been Deleted!")
        });

        ajax.fail(function(res){
            flash_message("Server error!")
        });
    });

    // ****************************************
    // Clear the form
    // ****************************************

    $("#clear-btn").click(function () {
        $("#book_id").val("");
        $("#flash_message").empty();
        clear_form_data()
    });

    // ****************************************
    // Search for a Book
    // ****************************************

    $("#search-btn").click(function () {

        let title = $("#book_title").val();
        let category = $("#book_category").val();
        let available = $("#book_available").val();

        let queryString = ""

        if (title) {
            queryString += 'title=' + title
        }
        if (category) {
            if (queryString.length > 0) {
                queryString += '&category=' + category
            } else {
                queryString += 'category=' + category
            }
        }
        if (available) {
            if (queryString.length > 0) {
                queryString += '&available=' + available
            } else {
                queryString += 'available=' + available
            }
        }

        $("#flash_message").empty();

        let ajax = $.ajax({
            type: "GET",
            url: `/books?${queryString}`,
            contentType: "application/json",
            data: ''
        })

        ajax.done(function(res){
            $("#search_results").empty();
            let table = '<table class="table table-striped" cellpadding="10">'
            table += '<thead><tr>'
            table += '<th class="col-md-1">ID</th>'
            table += '<th class="col-md-2">Title</th>'
            table += '<th class="col-md-2">Author</th>'
            table += '<th class="col-md-2">ISBN</th>'
            table += '<th class="col-md-2">Category</th>'
            table += '<th class="col-md-1">Available</th>'
            table += '</tr></thead><tbody>'
            let firstBook = "";
            for(let i = 0; i < res.length; i++) {
                let book = res[i];
                table +=  `<tr id="row_${i}"><td>${book.id}</td><td>${book.title}</td><td>${book.author}</td><td>${book.isbn}</td><td>${book.category}</td><td>${book.available}</td></tr>`;
                if (i == 0) {
                    firstBook = book;
                }
            }
            table += '</tbody></table>';
            $("#search_results").append(table);

            // copy the first result to the form
            if (firstBook != "") {
                update_form_data(firstBook)
            }

            flash_message("Success")
        });

        ajax.fail(function(res){
            flash_message(res.responseJSON.message)
        });

    });

})
