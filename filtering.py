import nltk
import re
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer

# Download required data
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('averaged_perceptron_tagger')

# Create objects
ps = PorterStemmer()
lm = WordNetLemmatizer()

# Read input text file
with open("input.txt", "r") as file:
    text = file.read()

# Remove special characters and numbers
text = re.sub(r'[^a-zA-Z\s]', '', text)

# Tokenization
words = word_tokenize(text)

# POS Tagging
pos_tags = nltk.pos_tag(words)

# Display all operations column-wise
print("MORPHOLOGICAL ANALYZER")
print("{:<15} {:<15} {:<15} {:<15} {:<15}".format(
    "Original Word", "Tokenized Word", "Stem", "Lemma", "POS"))

print("-" * 75)

# Original words
original_words = text.split()

for orig, word, (pos_word, tag) in zip(original_words, words, pos_tags):

    stem = ps.stem(word)
    lemma = lm.lemmatize(word)

    print("{:<15} {:<15} {:<15} {:<15} {:<15}".format(
        orig, word, stem, lemma, tag))
