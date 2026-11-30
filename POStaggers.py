import nltk

nltk.download(['punkt_tab', 'averaged_perceptron_tagger_eng'])

with open("input.txt", "r") as file:
    tokens = nltk.word_tokenize(file.read())

pos_tags = nltk.pos_tag(tokens)

print(f"{'Word':<20}{'POS Tag'}")
print("-" * 30)

for word, tag in pos_tags:
        print(f"{word:<20}{tag}")
