print("===================================")
print("       AI TEXT PREPROCESSOR")
print("===================================")

# Get text from the user
text = input("\nEnter a sentence: ")

# Remove unnecessary spaces
cleaned_text = text.strip()

# Convert text to lowercase
lowercase_text = cleaned_text.lower()

# Count characters and words
character_count = len(cleaned_text)
words = lowercase_text.split()
word_count = len(words)

# Replace a selected word
processed_text = lowercase_text.replace("python", "PYTHON")

# Display individual words
print("\n========== TEXT REPORT ==========")

print("Original text:", text)
print("Cleaned text:", cleaned_text)
print("Lowercase text:", lowercase_text)
print("Processed text:", processed_text)

print("\nWord count:", word_count)
print("Character count:", character_count)

print("\nIndividual words:")

for word in words:
    print("-", word)

print("\nText preprocessing completed!")