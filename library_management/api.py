import frappe

@frappe.whitelist()
def get_available_books():
    books = frappe.get_all(
        "Book",
        filters={"status": "Available"},
        fields=["name", "author"]
    )

    if not books:
        return {
            "message": "No books available",
            "books": []
        }

    return {
        "message": "Success",
        "books": books
    }