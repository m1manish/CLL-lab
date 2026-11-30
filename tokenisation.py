import nltk
from nltk.tokenize import word_tokenize

nltk.download('punkt')
nltk.download('punkt_tab')

with open("input.txt", "r", encoding="utf-8") as f:
    text = f.read()

tokens = word_tokenize(text)

with open("tokens.txt", "w", encoding="utf-8") as f:
    for token in tokens:
        f.write(token + "\n")

print("Tokenization completed!")
