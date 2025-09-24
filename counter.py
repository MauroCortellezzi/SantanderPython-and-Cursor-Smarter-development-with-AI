# 1. Ask the user for the path to a text file.  
path = input("Enter the path to a text file: ")

# 2. Read the text file.
try:
    with open(path, "r", encoding="utf-8") as file:
        text = file.read()
except FileNotFoundError:
    print("File not found.")
    exit()

# 3. Separate into words.

import re

words = re.findall(r"\w+", text.lower())

total_words = len(words)

print(f"Total words: {total_words}")

# (Optional) Display the 10 most frequent words and their count.

from collections import Counter

counter = Counter(words)

most_common = counter.most_common(10)

print("Most frequent words:")

for word, freq in most_common:
    print(f"{word}: {freq}")




 