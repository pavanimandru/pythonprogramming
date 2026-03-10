class book:
    total_books=0
    def __init__(self,title,author):
        self.title=title
        self.author=author
        book.total_books+=1
    @classmethod
    def from_string(cls,book_str):
        t,a=book_str.split("-")
        return cls(t,a)
    @staticmethod
    def validate(title):
        if len(title)<3:
            return False
        return True
b1=book.from_string("python-john")
b2=book("Electronics","Sam")
print(b1.validate(b2.title))