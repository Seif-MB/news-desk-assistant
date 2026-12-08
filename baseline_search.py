import sys

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from load_corpus import documents, ds



if len(sys.argv) < 2:
    print('Usage: python baseline_search.py "your query"')
    sys.exit(1)

query = " ".join(sys.argv[1:])


#  Initialisation of the TF-IDF vectorizer
vectorizer = TfidfVectorizer(stop_words="english")


# to vectorise a corpus
document_vectors = vectorizer.fit_transform(documents)



query_vector = vectorizer.transform([query])


#  Calculate cosine similarity
scores = cosine_similarity(
    query_vector, document_vectors
).flatten()



top_indices = scores.argsort()[::-1][:5]



categories = ds.features["label"].names

print(f'\nQuery: "{query}"\n')

if scores.max() == 0:
    print("No matching documents found.")
else:
    for rank, index in enumerate(top_indices, start=1):

        if scores[index] == 0:
            break

        document = ds[int(index)]
        category = categories[document["label"]]

        print(f"{rank}. (score {scores[index]:.3f})")
        print(f"Category: {category}")
        print(f"Text: {document['text']}")
        print()
