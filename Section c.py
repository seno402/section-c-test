class book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        self.is_borrowed = True
        print(self.title, "borrowed")

    def return_book(self):
        self.is_borrowed = False
        print(self.title,"borrowed")
        
print("harry potter author = JK rowling is borrowed")
print("harry potter author = JK rowling is returned")
print("wimpy kid  author = binny benson is borrowed")
print("wimpy kid author = binnny benson is returned")
print("IKIGKI guy author = ian leman is borrowed")
print("IKIGI guy author = ian leman is returned")
