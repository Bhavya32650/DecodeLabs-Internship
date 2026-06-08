from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Course dataset
courses = [
    "Python Artificial Intelligence Machine Learning",
    "Java Programming Software Development",
    "Web Development HTML CSS JavaScript",
    "Data Science Python Analytics",
    "Cloud Computing AWS DevOps"
]

# User input
user_interest = input("Enter your interests: ")

# Combine user profile and courses
data = [user_interest] + courses

# Convert text into numbers (TF-IDF)
vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(data)

# Similarity calculation
similarity = cosine_similarity(vectors[0:1], vectors[1:])

# Ranking
scores = similarity.flatten()

# Sort recommendations
recommended = sorted(
    zip(courses, scores),
    key=lambda x: x[1],
    reverse=True
)

print("\nRecommended Courses:\n")

for course, score in recommended[:3]:
    print(f"{course}  --> Match Score: {score:.2f}")