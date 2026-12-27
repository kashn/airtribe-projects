# Campus Library Manager

A small Python 3.12+ OOP project (standard library only) that models a campus library with `Book`, `Magazine`, and `DVD` items, `Member` borrowing/returning with validation, polymorphism, and encapsulation.

## How to run

```bash
python main.py
```

(or `python3 main.py` on macOS/Linux)

## Reflection

### 1. Why is `LibraryItem` abstract, and what happens if `DVD` forgets to write `late_fee()`?
`LibraryItem` is abstract because it represents a general concept rather than a specific item that can be lent on its own, and there is no single default late fee across all item types. Marking `late_fee()` with `@abstractmethod` forces every subclass to define its own rate. If `DVD` forgets to implement `late_fee()`, Python refuses to create a `DVD` object and raises a `TypeError` stating it cannot instantiate an abstract class without implementing `late_fee`.

### 2. What happens when you read `item.__available` from outside the class, and why do we use `is_available()` instead?
Reading `item.__available` from outside the class raises an `AttributeError` (for example, `'Book' object has no attribute '__available'`) because Python name-mangles double-underscore attributes to discourage direct external access. We use `is_available()` instead so the class controls how its internal state is read and updated—keeping availability consistent through `mark_borrowed()` and `mark_returned()` and preventing callers from accidentally corrupting it.

### 3. What is the difference between `LibraryItem.total_items` and `self.title`?
`LibraryItem.total_items` is a class attribute shared across the entire `LibraryItem` hierarchy, so every time any book, magazine, or DVD is created, the single shared counter increases by 1. In contrast, `self.title` is an instance attribute that belongs to one specific object, so each item stores its own independent title.
