from collections import Counter
import re

def count_words(filename):
    try:
        with open(filename, 'r') as f:
            text = f.read().lower()
        words = re.findall(r'\b[a-z]+\b', text)
        word_count = Counter(words)

        print(f"\nWord counts (alphabetical) from '{filename}':\n")
        for word, count in sorted(word_count.items()):
            print(f"  {word}: {count}")
    except FileNotFoundError:
        print(f"File '{filename}' not found.")

filename = input("Enter filename (e.g. sample.txt): ")
count_words(filename)