# Word Index Counter for the Book of John
# Case-sensitive counting

# Words we want to count
targets = ["Father", "God", "Christ", "Spirit", "life", "man"]

# Initialize dictionary with all counters set to zero
word_counts = {word: 0 for word in targets}

# Open and read the text file
with open("book of John text.txt", "r") as f:
    text = f.read()

# Split into individual words
words = text.split()

# Count the occurrences (case-sensitive)
for w in words:
    if w in word_counts:
        word_counts[w] += 1

# Display results
for word, count in word_counts.items():
    print(f"{word}: {count}")
