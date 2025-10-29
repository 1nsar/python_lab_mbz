
class Book: 
    def __init__(self, title, author, ISBN, publication_year, available):
        self.title = title 
        self.author = author 
        self.ISBN = ISBN 
        self.publication_year = publication_year
        self.available = available 

    def checkout(self): 
        if self.available: 
            self.available = False
            print("Book has been check out")
        else: 
            print("Book is already check out")
    
    def return_book(): 
        if not self.availbale:
            self.available = True 
            print("Book is currently not yet returned")
        else:
            print("Book is currently returned")


    def display_info():
        print(self.title , self.author, self.ISBN, self.publication_year, self.available)

# Create a Book class with the following requirements:
# • Attributes: title, author, ISBN, publication year, available (boolean)
# • Methods: checkout(), return book(), and display info()
# • Add validation to prevent checking out an already borrowed book