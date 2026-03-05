class Book: 
    def __init__(self, title, author):
        self.title = title
        self.author = author 
        self.available = True

    def borrow(self):
        if self.available:
            self.available = False
            print("Book borrowed")
            return True
        else:
            print("Book already borrowed")
            return False 


    def return_book(self):
        if not self.available:
            self.available = True 
            print("Book returned")
            return True 
        else:
            print("Book was not borrowed")
            return False

class Library:
    def __init__(self, name):
        self.name = name
        self.books = [] 

    def add_book(self, book):
        self.books.append(book)
    
    def list_books(self):
        for book in self.books :
            status = "available" if book.available else "borrowed"
            print(f"{book.title} - {status}") 
        
    def borrow_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book.borrow()
        print("Book not found in library")
        return False
        
    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():  
                return book.return_book()
        print("Book not found in the Library!")
        return False

class User :
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []

    def borrow_from_library(self, library, title):
        if library.borrow_book(title):
            for book in library.books:
                if book.title.lower() == title.lower():
                    if book not in self.borrowed_books:
                        self.borrowed_books.append(book)
                    return
                
    def return_to_library(self, library, title):
        for book in list(self.borrowed_books):
            if book.title == title:
                if library.return_book(title):
                    self.borrowed_books.remove(book)
                return

        print(f"{self.name} doesn't have this book!")

    def list_borrowed_books(self):
        if not self.borrowed_books:
            print(f"{self.name} has no borrowed books.")
            return
        print(f"{self.name}'s borrowed books:")
        for book in self.borrowed_books:
            print(f"- Book name:{book.title} - Book author:{book.author}")


if __name__ == "__main__":
    library = Library("City Library")
    library.add_book(Book("Binoayan", "Victor Hugo"))
    library.add_book(Book("Tan Tan", "Herge"))
    library.add_book(Book("The Hobbit", "J.R.R. Tolkien"))
    library.add_book(Book("1984", "George Orwell"))
    library.add_book(Book("The Little Prince", "Antoine de Saint-Exupery"))
    library.list_books()

    print("\n--- Creating a user and testing borrow ---")

    name = input("Your name: ").strip()
    if not name:
        name = "Guest"
    user = User(name)
    print(f"Hi {user.name}!")
    print("\nSimple Library CLI")
    print("commands : help, list, my, borrow, return, exit\n")

    while True :
        try:
            cmd = input("> ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print(f"\nBye {user.name}!.")
            break
        if cmd in ("exit", "quit"):
            print(f"Bye {user.name}!")
            break
        elif cmd == "help":
            print("help   -> Show Commends")
            print("list   -> Show Books in the Library")
            print("my     -> Show Books of the User")
            print("info   -> shoe library info")
            print("borrow -> borrow a book by title")
            print("return   -> return a book by title")
            print("exit   -> Quit the Programm!")
            

        elif cmd == "list":
            library.list_books()
        elif cmd == "my":
            user.list_borrowed_books()
        elif cmd == "info":
            print(f"Library: {library.name}")
            print(f"Total books: {len(library.books)}")
        elif cmd == "borrow":
            title = input("Title to borrow: ").strip().lower()
            if not title:
                print("Title can't be empty!")
            else:
                user.borrow_from_library(library, title)
        elif cmd =="return":
            title = input("Title to return: ").strip().lower()
            if not title:
                print("Title can't be empty!")
            else:
                user.return_to_library(library, title)
        else:
            print("Unknown Commend. Type 'help'.")

