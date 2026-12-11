#the startswith() method checks if the string starts with given value.
#If yes then True else False

text = "hello world"
print(text.startswith("hello"))  # True
print(text.startswith("world"))  # False

filename = "report_2026.pdf"
print(filename.startswith(("invoice_", "report_")))  # True
print(filename.startswith("2026", 7))               # True (checks starting at index 7)
