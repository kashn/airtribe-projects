# main.py
from models import Book, Magazine, DVD, LibraryItem, Member

book = Book("Python 101", 1, "A. Rao")
mag = Magazine("Tech Monthly", 2, 42)
dvd = DVD("Inception", 3, 148)

alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)

# 1. Borrowing with error handling
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)

# 2. Borrow-limit error and not-borrowed error, catching each
try:
    bob.borrow(mag)
    print("Bob borrowed:", mag.describe())
    bob.borrow(dvd)  # should fail: borrow limit reached
except ValueError as e:
    print("Could not borrow:", e)

try:
    alice.return_item(dvd)  # should fail: not borrowed by Alice
except ValueError as e:
    print("Could not return:", e)

fee = bob.return_item(mag, days_late=3)
print(f"Bob returned '{mag.title}' 3 days late. Late fee: Rs {fee}")
print("Alice's borrowed titles:", alice.borrowed_titles())
print("Bob's borrowed titles:", bob.borrowed_titles())

# 3. Polymorphism: one loop, no type checks
items = [book, mag, dvd]
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))

# 4. Class attribute shared by all objects
print("Total items created:", LibraryItem.total_items)

# 5. Encapsulation check
try:
    print(book.__available)
except AttributeError as e:
    print("Direct access to book.__available failed:", e)
print("Available via is_available():", book.is_available())