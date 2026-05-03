from sentence_transformers import SentenceTransformer, util

# 1. Load the "Meaning Map" (The model)
# The first time you run this, it will download the map (about 80MB)
model = SentenceTransformer('all-MiniLM-L6-v2')

# 2. Our "Toy Chest" of sentences
sentences = [
    "I love going out in the weekends",
    "Travelling is my hobby",
    "I really enjoy eating pizzas.",
    "A puppy is playing in the garden."
    "The weather is bright and sunny"
]

# 3. Vectorization: Turn sentences into numbers
sentence_embeddings = model.encode(sentences)

# Print the vectors
for sentence, embedding in zip(sentences, sentence_embeddings):
    print(f"\nSentence: {sentence}")
    print(f"Vector (first 10 of {len(embedding)} dims): {embedding[:10]}")

# 4. Your Search (The Query)
query = "I hate working out in the weekends."
query_embedding = model.encode(query)

# 5. Math Time! Find the closest "address"
# This looks for the sentence with the most similar meaning
hits = util.semantic_search(query_embedding, sentence_embeddings, top_k=1)

# 6. Show the result
best_match_idx = hits[0][0]['corpus_id']
print(f"\nYour Search: '{query}'")
print(f"AI's Best Match: '{sentences[best_match_idx]}'")