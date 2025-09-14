# Imports
from rapidfuzz import process, fuzz
from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# Approach 1: RapidFuzz for Fuzzy Matching
class RapidFuzzMatcher:
    def get_matches(self, user_input, dataset, limit=10):
        matches = process.extract(user_input, dataset, scorer=fuzz.WRatio, limit=limit)
        return matches

# Approach 2: SentenceTransformer for Similarity Matching
class SentenceTransformerMatcher:
    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def get_matches(self, user_input, dataset, limit=10):
        name_embeddings = self.model.encode(dataset, convert_to_numpy=True)
        user_vec = self.model.encode([user_input], convert_to_numpy=True)
        similarities = cosine_similarity(user_vec, name_embeddings)[0]
        ranked_idx = np.argsort(similarities)[::-1]
        results = [(dataset[i], similarities[i] * 100) for i in ranked_idx[:limit]]
        return results

# Main function
def main():
    # Read names from dataset.txt
    try:
        with open("task_1/dataset.txt", "r", encoding="utf-8") as f:
            names_dataset = [line.strip() for line in f if line.strip()]
    except Exception as e:
        print(f"Error: {e}")
        return None

    username = input("Enter a username: ")
    
    print("Choose an approach:")
    print("1. RapidFuzz (Fuzzy Matching)")
    print("2. Sentence Transformer (Similarity Matching)")
    
    choice = input("Enter your choice (1 or 2): ")

    if choice == '1':
        matcher = RapidFuzzMatcher()
        results = matcher.get_matches(username, names_dataset)
    elif choice == '2':
        matcher = SentenceTransformerMatcher()
        results = matcher.get_matches(username, names_dataset)
    else:
        print("Invalid choice. Please enter 1 or 2.")
        return

    if results:
        best_match = results[0][0]
        best_match_score = results[0][1]
        print(f"Best match for '{username}': {best_match} with score {best_match_score:.2f}")
        
        print("Top 10 matches:")
        for res in results:
            print(f" - {res[0]}: {res[1]:.2f}")

if __name__ == "__main__":
    main()