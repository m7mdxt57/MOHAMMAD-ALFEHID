# Python Programming (OOP)

**Programming course labs · Umm Al-Qura University · 2023**

Selected programs from my Python labs, cleaned up into runnable scripts. They focus on object-oriented design: classes, methods, inheritance, and file handling.

| File | What it does | Concepts |
|---|---|---|
| [`shopping_cart.py`](shopping_cart.py) | Menu-driven online shopping cart: add, remove, and change items, then print totals and descriptions | Classes, composition, lists, menus |
| [`student_scores.py`](student_scores.py) | Loads scores from a text file and reports count, average, max, and curved scores | File I/O, class methods, list comprehensions |
| [`course_info.py`](course_info.py) | Course and OfferedCourse classes that print course details | Inheritance, `super()` |

## Run
```bash
python shopping_cart.py
python student_scores.py sample_scores.txt
```

Example output of `student_scores.py`:
```
shape = 10
Average score = 78.50
Max score = 95
Curved scores [77, 90, 69, 96, 83, 93, 64, 100, 75, 88]
```
