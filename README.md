# Library CLI (Simple OOP Practice)

This is a small command-line project written in Python to practice basic Object Oriented Programming concepts.

I built this as a simple exercise while learning Python and working through CS50 style programming practice.

The program simulates a very small library system where a user can:

- view available books
- borrow a book
- return a book
- see which books they currently have

## How it works

When the program starts, it asks for the user's name.  
The user can then interact with the library through simple commands (list, borrow, return, etc.).
Borrowed books are tracked for that user during the session.

## Commands

After running the program you can use these commands:

help → show all commands  
list → show books in the library  
my → show books borrowed by the user  
borrow → borrow a book by title  
return → return a borrowed book  
info → show library information  
exit → quit the program

## How to run

Make sure Python is installed, then run:

```bash
python app.py
