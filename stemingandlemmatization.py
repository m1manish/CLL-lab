import nltk
from nltk.stem import PorterStemmer, WordNetLemmatizer

nltk.download('wordnet')

stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()

with open("filtered.txt", "r", encoding="utf-8") as f:
    words = f.read().splitlines()

with open("output.txt", "w", encoding="utf-8") as f:

    f.write("WORD\t\tSTEMMING\tLEMMATIZATION\n")
    f.write("-" * 55 + "\n")

    for word in words:
        stem = stemmer.stem(word)
        lemma = lemmatizer.lemmatize(word, pos="v")

        f.write(f"{word:<16}{stem:<16}{lemma}\n")

print("Stemming and Lemmatization completed!")
