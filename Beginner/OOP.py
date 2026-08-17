# Example of class object and class attributes in Python

class Book:
    # class attribute shared by all instances
    category = 'Literature'

    def __init__(self, title, author, pages):
        # instance attributes unique to each object
        self.title = title
        self.author = author
        self.pages = pages

    @staticmethod
    def format_book_info(title, author):
        # static method that does not use self or cls
        return f"{title} by {author}"

    def show_info(self):
        # instance method using self to access instance attributes
        return f"Title: {self.title}, Author: {self.author}, Pages: {self.pages}, Category: {Book.category}"


# using the from keyword to import only this class name if this file is used as a module
if __name__ == '__main__':
    # create class objects (instances) using the constructor
    book1 = Book('Pride and Prejudice', 'Jane Austen', 432)
    book2 = Book('Animal Farm', 'George Orwell', 112)

    print(book1.show_info())
    print(book2.show_info())

    # call static method
    short_info = Book.format_book_info(book1.title, book1.author)
    print('Static method output:', short_info)
